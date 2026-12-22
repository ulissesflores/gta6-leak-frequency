## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python run_all.py   # must end with: provenance verified`
- [ ] `python3 -I make_provenance.py --verify`
- [ ] `ruff check . && ruff format --check .`
- [ ] `python -m interrogate common.py run_all.py make_provenance.py recompute_results.py verify_paper_numbers.py verify_sealed_chain.py scripts/verify_chain.py tools/ tests/ assets/brand/make_brand.py`
- [ ] I did not edit a file of the sealed run (`runs/*/manifest.json` and its leaves) or a file covered by `SHA256SUMS`, or this is a new version
- [ ] A number, a claim or a behaviour changed: the test that locks it changed too
- [ ] No secret, token, personal path or e-mail address in the diff
- [ ] No address, mirror, copy or instruction to obtain leaked or stolen material in the diff or the description (it is deleted and reported)

By contributing you agree that your contribution is licensed under the terms in `NOTICE`.
