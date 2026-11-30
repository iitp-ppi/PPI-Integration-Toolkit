# Existing PPI demos: execution and scoring review

The three current notebook filenames are retained. Run their labeled sections rather than **Run all**. Keep original-input access restricted to authorized reviewers; private receptor files are not embedded or published with this code.

## 1. Protein complex: original human EGFR / 5SX4

In Colab choose a T4 GPU, run the DockQ scoring function definition, then the three cells under **Re-run the original human EGFR / 5SX4 case**. Select the original antibody and antigen PDB files from the evaluation inputs. This requires download access to those files; the code does not change Drive sharing. The isolated runtime uses Python 3.10, Torch 2.1.2+cu121 and DGL 2.0.0+cu121 without changing the notebook's default Python.

Run the scoring cell using the same public 5SX4 reference for both fresh and archived predictions. Keep those results separate, and do not infer an official project KPI or claim exact historical reproducibility without the original run configuration.

## 2. EGFR ligand case study

The quick-start 2ITZ section is a short smoke test, not the old three-way comparison. To run the historical comparison, run the isolated quick-start dependency setup, then follow the original sections and upload both authentic receptor files. The default historical center uses the specified residues on the mutant receptor; it is distinct from the optional SwinSite-predicted center. A CPU run of the three original receptor/ligand configurations using the notebook's documented **light** parameters completed with 50 poses each. Original-mode validation is separate.

The second ligand's literal historic SMILES is not equivalent to RCSB component 1C9 (dacomitinib). The historical literal-input run and the additional 1C9 run must be reported separately, not described as interchangeable. Neither internal docking energy nor the pose count is an experimentally measured RMSD.

## 3. Mutation-effect example

The public 4I24 quick start uses RCSB component 1C9 and generates five poses. The existing BindingRMSD re-scoring step successfully returned five predicted RMSDs in a CPU check of this example. Those are model predictions, not measured RMSDs or an estimate of mutation effect. The old experimental RMSD plotting cells depend on the historical rmsd.info and corresponding ranked pose set; these were not bundled in the discovered input folders. Do not substitute a new value for the missing historical reference.

## Pocket check shared by ligand examples

On the public 4I24 example, the current pinned SwinSite top pocket gives DCC 3.482 Å and DCA 1.217 Å against the specified chain-A 1C9 reference. The old BsiteP displayed table contains 14 rows per chain and the new table 11; only 7 entries per chain overlap using the same display numbering. This is not the same old pocket list, and it does not change the default historical manual-center comparison.

Before sharing this guide, confirm that the reviewers can download the authorized input files and run the labeled sections in a fresh Colab session.
