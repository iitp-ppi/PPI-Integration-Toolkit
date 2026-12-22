# PPI-Integration-Toolkit.

## Acknowledgments
This work was supported by the Institute for Information & Communications Technology Planning & Evaluation (IITP) grant funded by the Korea government (MSIT).

## To install
```bash
git clone --recursive https://github.com/iitp-ppi/PPI-Integration-Toolkit.git
cd PPI-Integration-Toolkit
conda env create --file environment.yml

conda activate ppi-toolkit
```
## Document
[API Document](https://iitp-ppi.github.io/PPI-Integration-Toolkit/)

### Example documentation checks

[Browse examples](https://iitp-ppi.github.io/PPI-Integration-Toolkit/examples/index.html)
or see the [execution review](examples/REVIEW_EXECUTION.md). The historical
mutation example contains three saved errors. The documentation check reports
saved errors as warnings. A passing check does not establish that notebooks run.

To check a checkout locally, use a separate Python 3.12 environment.

```bash
python -m pip install -r scripts/docs-check-requirements.txt
python scripts/check_docs.py
```

The check reads the environment metadata, compares notebook downloads and
source copies byte for byte, and checks menu titles, links and rendered code.
It does not install the Toolkit, execute notebooks or rebuild the API.
Run **Check Toolkit documentation** in Actions for a read-only check.
**Verify and publish Toolkit documentation** checks pull requests and publishes
the committed HTML from main only after validation succeeds.

## License

The licensing for this project is as follows:

- For submodule repositories with a specified license:
  - The submodule follows its specified license.
- All other parts of this project are licensed under the Apache License 2.0.
