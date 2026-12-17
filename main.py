"""Fastest CSV Dedupe Sprint in Node entry, written deterministically.

The entry text is a complete Node program (main.mjs) that reads
/input/<id>.in and writes the deduplicated CSV to /output/<id>.out:
header printed once unchanged, exact duplicate data rows removed
keeping the first occurrence in original order, rows compared as
whole lines, a single trailing empty line ignored, and every output
line ending in a newline.

Writes the entry to entry.txt inside $MAKEFUN_OUTPUT_DIR when set,
otherwise /output/entry.txt, falling back to ./entry.txt.
Stdlib only, no randomness, no network.
"""

import os
from pathlib import Path

# One pass with a Set for O(1) row lookups; sync file I/O keeps it
# lean. With no argument it processes every /input/*.in file; an
# argument names a single <id> (with or without the .in suffix).
ENTRY = """import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
// CSV dedupe: header once, first occurrence kept, original order.
const ids=process.argv[2]
  ?[process.argv[2].replace(/\\.in$/,'')]
  :readdirSync('/input').filter(f=>f.endsWith('.in')).map(f=>f.slice(0,-3));
mkdirSync('/output',{recursive:true});
for(const id of ids){
  const lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');
  if(lines.at(-1)==='')lines.pop(); // final newline
  if(lines.length>1&&lines.at(-1)==='')lines.pop(); // one trailing empty line
  const seen=new Set(),out=[];
  for(let i=0;i<lines.length;i++){
    const row=lines[i];
    if(i===0){out.push(row);continue;} // header, unchanged
    const before=seen.size; // one Set lookup per row
    seen.add(row);
    if(seen.size>before)out.push(row);
  }
  writeFileSync(`/output/${id}.out`,out.length?out.join('\\n')+'\\n':'');
}
"""

MAX_CHARS = 1000


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    payload = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"
    assert len(payload) <= MAX_CHARS, len(payload)
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
