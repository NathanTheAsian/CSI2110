from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile

root = Path(__file__).resolve().parents[2] / 'assignments/P2'
shutil.copyfile(Path(__file__).parent / 'report.pdf', root / 'report.pdf')
archive = root / 'P2_submission.zip'
main_sources = ['Partition.java', 'ListPartition.java', 'GridNetwork.java',
                'DijkstraPaths.java', 'RoadAnalysis.java', 'TestGridNetwork.java',
                'TestExample1.java']
files = [root / name for name in main_sources + ['report.pdf', 'report.tex']]
files += list((root / 'net/datastructures').glob('*.java'))
files += [root / f'{name}{suffix}.txt' for name in ['sample'] + [f'test{i}' for i in range(1, 9)]
          for suffix in ['', '-output']]
files += [p for p in (root / 'tests').iterdir() if p.suffix in {'.java', '.py', '.txt'}]
assert all(p.is_file() for p in files)
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as bundle:
    for path in sorted(files):
        bundle.write(path, path.relative_to(root).as_posix())
with tempfile.TemporaryDirectory(prefix='p2-archive-') as directory:
    extracted = Path(directory)
    with zipfile.ZipFile(archive) as bundle:
        assert bundle.testzip() is None
        bundle.extractall(extracted)
    # Verify the exact compile command documented by the assignment.
    subprocess.run(['javac'] + [p.name for p in extracted.glob('*.java')], cwd=extracted, check=True)
    # Recheck the packaged code, dependencies, fixtures and expected results in isolation.
    result = subprocess.run(['python', str(extracted / 'tests/verify_submission.py')],
                            text=True, capture_output=True, check=True)
    print(result.stdout)
    for path in files:
        if path.name.endswith('-output.txt') or path.name.endswith('-expected.txt'):
            assert path.read_bytes() == (extracted / path.relative_to(root)).read_bytes(), path.name
print(f'Archive verified: {archive.name}; {len(files)} files; {archive.stat().st_size} bytes')
