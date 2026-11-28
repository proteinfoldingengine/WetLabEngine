"""One fresh Gemini generation scoped to PR #183 review jobs (a) and (b)."""
import json
import os
import urllib.request
from pathlib import Path

MODEL = 'gemini-3.1-pro-preview'
PACKET_SHA = 'b09808acf6aac33e6385c4956253b130420a3059'
AUDIT = Path('ResearchHistory/UQCF-GEM/research/physical-bridge/harper-coherence-audit')


# The deposited table has no unit in its header. The unit comes from the paper.
FIG3E_EVIDENCE = """Published article: Semeghini et al., Science 374, 1242–1247 (2021),
doi:10.1126/science.abi8794, p. 1244, Fig. 3C–F and accompanying paragraph.
https://eapg.mit.edu/wp-content/uploads/2022/10/Quantum-Liquid-Semeghini-science.abi8794.pdf#page=3
Panel E axis labels: “Quench time (ns)” and “Parity”. Panel D shows the pulse
after state preparation. At preparation detuning Δ/Ω = 4, the authors varied
the duration of a resonant quench and read out the parity of a Z string dual
to the target X loop. The caption describes the purpose: “we identified
the time τ for which the mapping in (C) is implemented.”

Harvard Dataverse, doi:10.7910/DVN/BDCTRX, Fig3E.tab, datafile 5205453.
https://dataverse.harvard.edu/api/access/datafile/5205453
Full data transcription (whitespace normalized):
quenchtime Parity
5.0 0.07914230019493178
8.0 0.06106519742883378
11.0 0.03328645100796999
14.0 0.002686202686202687
17.0 0.009691232814965065
20.0 -9.456264775413699E-4
23.0 0.002591068434689833
26.0 0.05907172995780591
29.0 0.09221466364323508
32.0 0.0780480050866317
34.99999999999999 -0.001336793268852717
38.0 -0.007007007007007008
41.0 0.003073613032119258
44.0 0.00529100529100529
"""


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
    replay = (audit / 'replay.py').read_text(encoding='utf-8')
    return f'''You are an independent scientific reviewer. Do not upgrade any claim status. Do not treat this as a hardware result.

Pinned packet SHA: {PACKET_SHA}

Review exactly two jobs and return one JSON object with keys:
verdict (ACCEPTED, REVISE, or FAIL),
findings, missing_assumptions, counterexamples, limitations, constructive_analysis (each an array of strings),
native_bridge_status (must be NOT_DERIVED unless the sources already say otherwise; do not upgrade it),
job_a (object with verdict and notes),
job_b (object with verdict and notes).

Job (a). Independently reproduce the Harper comparison in this audit: the March 100-site, 500-flux spectrum; the two lifetime increments that differ by a factor of 100; and the fixed-Hamiltonian dephasing family that yields distinct envelopes (including the exploratory 100 µs vs 50.1957 µs comparison at flux 308/499). Say whether the written argument and recorded results.json are consistent, and what would be needed to re-derive the numbers from the sources.

Job (b). Review this proposed correction against the primary evidence below.
The March attribution of 85.0063 µs, 23.0243 k_B and F(k) ≈ 0.00578 to
Semeghini et al. Fig. 3E is withdrawn. The panel calibrates a basis-rotation
pulse from a parity revival near 30 ns. The March Harper entropy formula
rounds to 23.0243 k_B. Neither a coherence lifetime, an entropy, nor F(k) is
reported by this panel. The origins of the other two March numbers are
outside the evidence supplied here.

Independently identify the axes, preparation, observable and purpose. From
the table compute the sample count, scan range, time and value of the largest
sample. Distinguish this sample from the authors' approximate calibration.
Check the entropy arithmetic in march_numbers() against ln(10^10).
Evaluate whether the corrected statement is supported. Identify any errors
or gaps, including in the supplied evidence. You may reject either job.
Use ACCEPTED, REVISE, or FAIL for each job. Put supporting observations in
the job notes; findings is the list of unresolved substantive errors.

Primary evidence for job (b):
{FIG3E_EVIDENCE}

Pinned replay.py for the March arithmetic and Harper calculation:
{replay}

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
        for job in ('job_a', 'job_b'):
            require(isinstance(verdict.get(job), dict) and verdict[job].get('verdict') == 'ACCEPTED', f'{job} was not accepted')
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
