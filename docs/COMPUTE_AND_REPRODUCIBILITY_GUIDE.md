# Reproducibility Standards for Computational Biology & NGS Sprints
1. Pin all packages in `environment.yml` or `requirements.txt`.
2. Fix random seeds (`numpy`, `random`, `torch`) in every modeling script.
3. Never commit raw multi-GB FASTQ/BAM files; document accession IDs (NCBI SRA/GEO/PDB) in `data/README.md`.
4. Follow containerized workflow standards inspired by [nf-core](https://github.com/nf-core/configs).
