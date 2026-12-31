# Week 3 — Blockchain hands-on lab

Python implementation of the Week 3 lab on blocks, transactions, chain linking, tampering and proof of work. Includes five experiments and all three student challenges.

## Getting started

1. Extract the ZIP file. Open the extracted `blockchain-lab` folder in VS Code (File → Open Folder).
2. Open Terminal → New Terminal. Check `python --version`. If unavailable, try `py --version` on Windows or `python3 --version` on macOS/Linux.
3. Before running, write your own predictions in your observation book.
4. Run each experiment separately using the table below, and record the actual output. All files use only Python's standard library; no pip installation needed.

| Command | Purpose |
| --- | --- |
| `python exp1.py` | SHA-256 hash fingerprints |
| `python exp2.py` | Transaction hashes and balances |
| `python exp3.py` | Three-block chain and links |
| `python exp4.py` | Tampering and re-mining |
| `python exp5.py` | Mining difficulty and duration |
| `python challenge1.py` | Append a fourth block with two transactions |
| `python challenge2.py` | Delete the middle block and detect the broken link |
| `python challenge3.py` | Reject overspending with balance-aware validation |

Use the same alternative Python command from step 2 if needed.

### Run everything and save your output automatically

```bash
python run_all.py
```

This runs all eight programs in separate processes, displays their outputs, and creates `my_practical_output.txt`. Run each program separately if your instructor asks to see it or needs separate screenshots. `chain.py` is the shared main module; it produces no output on its own.

The original lab's code is used for the main module and Experiments 1–5. The challenge files are worked solutions. In Challenge 1, the two selected transactions are Asha → Meena (10) and Ravi → Asha (5). Challenge 3 defines a balance-aware validator while leaving the original validator unchanged for Experiment 4.

## Observation book

Use `observation_book_guide.txt` for aims, prediction prompts, observations, results and viva preparation. Copy programs from the corresponding Python files if handwritten source code is required. Write predictions before running. Record your own actual output and mining timings after execution.

`sample_test_output.txt` contains a reference run from the preparation environment, not your own execution evidence. Your mining times may differ.

## GitHub submission

After you run and understand the experiments:
1. Sign in to https://github.com and create a repository named `blockchain-week3-lab`.
2. In the repository use the web upload option (typically Add file → Upload files, or the uploading an existing file link in a new empty repository).
3. Select all ten Python files, README.md, your generated my_practical_output.txt, and any screenshots required by your instructor. Do not upload the ZIP, __pycache__, or the supplied sample output as your own result.
4. Commit the uploaded files and copy your repository URL. Use the visibility requested by your instructor.

## Assessment checklist (20 marks)

- Predictions before running (4 marks)
- Experiments 1–5 completed and recorded (8 marks)
- Explanation of chain linking and tampering (4 marks)
- Student challenges (4 marks)

## Notes

This is an educational single-computer blockchain, not a production cryptocurrency. The original validator checks hashes, proof of work and links, but not signatures or account balances. The extra balance rule in Challenge 3 addresses overspending, not all potential security issues.
