# Reproducing the recovery calculations

Run in this directory with assertions enabled. Tested with Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0 and Node 24.24.0. The two archived result files are the original bytes. See [provenance](provenance.json) for recorded identities and original locations of additional historical materials.

~~~sh
set -e
for name in crossing39 check39 loop39 twist39
do
  python -B "$name.py" > "$name.check"
  cmp "$name.json" "$name.check"
done
node test39.cjs
~~~

The [first method](crossing39.py) holds the legacy raw convention fixed. The [second method](check39.py) varies it as an extra control. Compare the full normalized grids and column zero of the raw grids. The loop reconstruction uses high precision. The interactive controls use floating point. All 2,172 settings were compared with direct powers.

These are retrospective checks. No complete rerun of the historical workflows or new numbered stage is claimed. [Batch 38 instructions](../batch38/README.md#reproduction) · [Return to the register](README.md)
