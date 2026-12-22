# Verification guide

The [release for Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) has the combined paper, the complete certificate ZIP and [their SHA-256 values](SHA256SUMS). Use the file named **Erdos-273-Sergio-Perez-certificates.zip** for the large data. GitHub’s automatic source archives contain the repository and the quick checks.

## 1. Independent finite check

From a clean checkout, use Python 3.10 or later in normal mode. Only the standard library is needed.

~~~sh
python3 -B quick/check.py > local-output.txt
cmp quick/expected.txt local-output.txt
~~~

The first part enumerates the classes at 4, 6, 10, 12, 16 and 18 up to the normalization of Note 20. It checks intersection counts against a direct scan and verifies the changes of variables. It compares all 220 intersection graphs for the 1,152 assignments and checks that the minimum gap count 247 and the maximum singleton count 429 are sharp.

The second part takes [the list after Note 19](quick/cases.csv) as input. It checks that the parity restriction in Note 21 leaves 146 normalized assignments in 19 classes up to symmetry. The third part uses the residue maps in [maps23.txt](quick/maps23.txt). Given the earlier exclusions, it checks that the 48 placements in the last subcase have equivalent gap sets, with 144 even gaps and 100 odd gaps per 720. These two parts do not prove the preceding exclusions.

## 2. Reconstruct the computation

Download both assets and SHA256SUMS into a clean directory. On macOS or a Linux installation with shasum, use

~~~sh
shasum -a 256 -c SHA256SUMS
unzip Erdos-273-Sergio-Perez-certificates.zip
cd Erdos-273-Sergio-Perez
python3 -B prepare.py --check
python3 -B prepare.py
~~~

On Linux, sha256sum -c SHA256SUMS also works. Allow about 4 GB of free disk space for the extraction and additional working space for table rebuilds. The preparation script verifies the shared inputs, decompresses individual data files and creates the proof directories. To extract only a selection, give the desired note numbers, for instance “python3 -B prepare.py 20 21 25” in place of the last command. Use a fresh destination with --out when repeating.

Each directory under expanded contains the relevant README. Notes 7 and 8 share one directory. The supplied version of Note 8 uses the corrected three-term logarithm estimate. Verification of the final inequalities assumes valid input tables. Review the mathematical arguments in the notes separately and follow the individual instructions to regenerate the tables. Full regeneration can take hours. Some stages use a POSIX shell and a C++17 compiler with 128-bit integer support.

## 3. Inspect the final special case

From the extracted package directory run

~~~sh
(cd expanded/note-20 && python3 -B verify.py > local-output.txt && cmp expected.txt local-output.txt)
(cd expanded/note-21 && python3 -B rules21.py)
(cd expanded/note-25 && python3 -B rules25.py)
~~~

For the final three trees, change to expanded/note-25 and run

~~~sh
python3 -B integrity.py
python3 -B check_stage.py
python3 -Bu verify.py > local-output.txt
cmp expected.txt local-output.txt
~~~

The reference run checks 1,172 terminal branches and 90,603 weighted inequalities for the excluded representative (17,71). The representative (17,9) remains. The local README gives the optional C++ accelerator and further tests.

The release was unpacked from scratch. File hashes, the restored proof inputs and the finite checks were compared with the development copies. The combined PDF was checked against the individual page renderings. These are reproducibility checks. They do not independently establish the validity of the mathematics.
