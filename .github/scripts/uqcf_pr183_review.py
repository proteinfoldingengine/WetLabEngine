"""One fresh Gemini generation scoped to PR #183 review jobs (a) and (b)."""
import json
import os
import urllib.request
from pathlib import Path

MODEL = 'gemini-3.1-pro-preview'
PACKET_SHA = 'b09808acf6aac33e6385c4956253b130420a3059'
AUDIT = Path('ResearchHistory/UQCF-GEM/research/physical-bridge/harper-coherence-audit')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def parse_json(raw):
    if isinstance(raw, bytes):
        raw = raw.decode('utf-8')
    return json.loads(raw)


def build_prompt(packet):
    audit = packet / AUDIT
    readme = (audit / 'README.md').read_text(encoding='utf-8')
    protocol = (audit / 'PROTOCOL.md').read_text(encoding='utf-8')
    results = (audit / 'results.json').read_text(encoding='utf-8')
    return f'''You are an independent scientific reviewer. Do not upgrade any claim status. Do not treat this as a hardware result.

Pinned packet SHA: {PACKET_SHA}

Review exactly two jobs and return one JSON object with keys:
verdict (ACCEPTED, REVISE, or FAIL),
findings, missing_assumptions, counterexamples, limitations, constructive_analysis (each an array of strings),
native_bridge_status (must be NOT_DERIVED unless the sources already say otherwise; do not upgrade it),
job_a (object with verdict and notes),
job_b (object with verdict and notes).

Job (a). Independently reproduce the Harper comparison in this audit: the March 100-site, 500-flux spectrum; the two lifetime increments that differ by a factor of 100; and the fixed-Hamiltonian dephasing family that yields distinct envelopes (including the exploratory 100 µs vs 50.1957 µs comparison at flux 308/499). Say whether the written argument and recorded results.json are consistent, and what would be needed to re-derive the numbers from the sources.

Job (b). Verify the Fig. 3E units and measurement protocol associated with the Semeghini 2021 Harvard Dataverse quench (doi:10.7910/DVN/BDCTRX) that the March 2025 / Retained Atlas reading list quotes (τ_coherence = 85.0063 µs, S_eff = 23.0243 k_B, F(k) ≈ 0.00578). Check units and the published measurement protocol. This audit packet does not itself re-derive Fig. 3E; report whether those quoted figures are consistent with the published protocol and units, and keep that check separate from job (a).

PROTOCOL.md:
{protocol}

README.md:
{readme}

results.json:
{results}
'''.encode('utf-8')


def call_model(out, key, prompt):
    endpoint = 'https://generativelanguage.googleapis.com/v1beta/models/' + MODEL
    headers = {'x-goog-api-key': key}
    with urllib.request.urlopen(urllib.request.Request(endpoint, headers=headers, method='GET'), timeout=60) as response:
        metadata_raw = response.read()
    (out / 'model_metadata.json').write_bytes(metadata_raw)
    metadata = parse_json(metadata_raw)
    require(metadata.get('name') == 'models/' + MODEL and 'generateContent' in metadata.get('supportedGenerationMethods', []), 'Requested model unavailable')
    body = {'contents': [{'role': 'user', 'parts': [{'text': prompt.decode('utf-8')}]}],
            'generationConfig': {'temperature': 0, 'maxOutputTokens': 32768, 'responseMimeType': 'application/json'}}
    request_raw = (json.dumps(body, ensure_ascii=False, sort_keys=True) + '\n').encode('utf-8')
    (out / 'request.json').write_bytes(request_raw)
    request = urllib.request.Request(endpoint + ':generateContent', data=request_raw, headers={**headers, 'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(request, timeout=600) as response:
        raw = response.read()
    (out / 'response.json').write_bytes(raw)
    return raw


def parse_response(raw):
    response = parse_json(raw)
    require(not response.get('promptFeedback', {}).get('blockReason'), 'Blocked prompt')
    candidates = response.get('candidates')
    require(isinstance(candidates, list) and len(candidates) == 1, 'Expected exactly one candidate')
    candidate = candidates[0]
    require(candidate.get('finishReason') == 'STOP', 'Incomplete review response')
    parts = candidate.get('content', {}).get('parts', [])
    texts = [p['text'] for p in parts if not p.get('thought', False) and isinstance(p.get('text'), str)]
    require(bool(texts), 'No visible review text')
    answer = '\n'.join(texts).strip().encode('utf-8')
    verdict = parse_json(answer)
    require(isinstance(verdict, dict) and verdict.get('verdict') in ('ACCEPTED', 'REVISE', 'FAIL'), 'Invalid verdict')
    require(all(isinstance(verdict.get(k), list) for k in ('findings', 'missing_assumptions', 'counterexamples', 'limitations', 'constructive_analysis')), 'Invalid review arrays')
    require(verdict.get('native_bridge_status') in ('NOT_DERIVED', 'DERIVED_FROM_SOURCES'), 'Invalid claim scope')
    returned = response.get('modelVersion')
    require(isinstance(returned, str) and (returned == MODEL or returned.startswith(MODEL + '-')), 'Missing or unexpected returned model')
    return answer, verdict, returned


def main():
    out = Path('pr183_review')
    out.mkdir(exist_ok=True)
    manifest = {'status': 'INCOMPLETE', 'model_requested': MODEL, 'packet_sha': PACKET_SHA}
    try:
        integrity = parse_json((Path('pr183_integrity') / 'integrity.json').read_bytes())
        require(integrity.get('status') == 'PASS' and integrity.get('packet_sha') == PACKET_SHA, 'Integrity not passed for pinned packet')
        packet = Path(os.environ.get('PACKET_ROOT', 'packet')).resolve()
        prompt = build_prompt(packet)
        (out / 'prompt.txt').write_bytes(prompt)
        raw = call_model(out, os.environ['GEMINI_API_KEY'], prompt)
        answer, verdict, returned = parse_response(raw)
        (out / 'review.txt').write_bytes(answer)
        (out / 'verdict.json').write_text(json.dumps(verdict, indent=2, sort_keys=True) + '\n')
        manifest.update(model_returned=returned, status=verdict['verdict'])
        require(verdict['verdict'] == 'ACCEPTED' and all(verdict[k] == [] for k in ('findings', 'missing_assumptions', 'counterexamples')), 'Review not accepted or unresolved substantive finding')
        require(verdict.get('native_bridge_status') == 'NOT_DERIVED', 'Do not upgrade native-bridge status')
        print('Independent Gemini PR183 review ACCEPTED; raw evidence retained.')
    except Exception as exc:
        (out / 'failure.json').write_text(json.dumps({
            'status': 'REVIEW_NOT_ACCEPTED_OR_INFRASTRUCTURE_FAILURE',
            'error_type': type(exc).__name__,
            'http_status': getattr(exc, 'code', None),
        }, indent=2) + '\n')
        raise SystemExit('Review incomplete or not accepted; sanitized evidence retained, no secrets printed.')
    finally:
        manifest['artifact_hashes'] = {p.name: __import__('hashlib').sha256(p.read_bytes()).hexdigest()
                                       for p in sorted(out.iterdir()) if p.is_file() and p.name != 'manifest.json'}
        (out / 'manifest.json').write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')


if __name__ == '__main__':
    main()
