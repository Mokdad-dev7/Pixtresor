# Photo vault website

The website files are in the main folder: one page per language, plus a guide.

To change something, edit `source/text.py` (words and prices) or the settings at the top of `source/make.py` (name, address, sign-up form). Then run `python3 make.py` inside `source` and copy the new `site` folder over the main folder.

The site asks Google not to list it until `LISTED` is set to `True` in `source/make.py`.
