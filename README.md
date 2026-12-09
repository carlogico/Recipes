# Recipes

![CI](https://github.com/carlogico/Recipes/actions/workflows/main.yml/badge.svg)

To build with sphinx, `cd` to the `docs` folder and `make html` or `make latexpdf`.

For a quick overview, go to the [introduction](docs/source/Recipes/Introduction/Introduction.rst),
or a built version is [here](https://carlogico.github.io/Recipes/index.html), built
[using GitHub Actions](.github/workflows/main.yml) and hosted by GitHub Pages.

A template for a recipe `.rst` file is [here](template.rst).

## Photos

Photos often carry GPS coordinates of where they were taken. After cloning, run
this once so a pre-commit hook strips image metadata automatically (requires
[exiftool](https://exiftool.org/): `brew install exiftool` or
`apt install libimage-exiftool-perl`):

```
git config core.hooksPath .githooks
```

CI also fails any pull request that adds an image with location data.

To contribute, follow https://jarv.is/notes/how-to-pull-request-fork-github/ or https://docs.github.com/en/github/collaborating-with-issues-and-pull-requests/creating-a-pull-request-from-a-fork.