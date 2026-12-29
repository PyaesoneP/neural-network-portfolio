# Pyae Sone, as a neural network

An interactive portfolio that draws a career from medicine to AI engineering as a five-layer neural network. Each bead is a skill, a place or a project, and the lines show what led to what.

**[Explore it](https://pyaesonep.github.io/neural-network-portfolio)**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/network-dark.webp">
  <img src="docs/images/network-light.webp" alt="The portfolio: a panel of text on the left and five columns of connected, coloured beads on the right">
</picture>

- **Forward pass** sends a pulse from the first layer to the last.
- **Trace a path** finds the shortest route between any two beads, such as medicine to a triage app.
- **Timeline** rearranges everything by year, 2015 to 2026.
- **Search** covers names, tags and descriptions, and any bead can be shared as a link (`?node=aegis_md`).

It works with touch, mouse or keyboard, follows your light or dark theme, and turns motion off if your system asks for less. Without JavaScript the content appears as a plain list.

| Key | | Key | |
| --- | --- | --- | --- |
| `F` | Forward pass | `D` | Light or dark |
| `P` | Trace a path | `L` | Bead labels (desktop) |
| `T` | Timeline or network | `R` | Reset the view |
| `A` | Activation levels | `/` | Search |
| | | `Esc` | Close |

## Run it

There is no build step. The page loads its data over HTTP, so it needs a local server:

```bash
git clone https://github.com/PyaesoneP/neural-network-portfolio.git
cd neural-network-portfolio
python -m http.server 8000      # http://localhost:8000
```

To publish it, upload the folder to any static host.

## Change the content

Everything shown comes from `data/network.json`. A bead looks like this:

```json
{
  "id": "medical",
  "name": "Medical Background",
  "icon": "fa-user-md",
  "description": "One or two sentences.",
  "tags": ["Medicine", "Clinical"],
  "activation": 0.95,
  "year": 2015,
  "links": [{ "label": "Code", "url": "https://..." }]
}
```

`activation` is a self-assessed level from 0 to 1, and `links` is optional. Lines are listed under `connections` as `{ "from", "to", "strength" }`.

After editing, update the plain list in `index.html` and check your work:

```bash
python scripts/sync_content.py
python -m unittest discover tests
```

A new icon also needs a rule in `css/fa-subset.css`; the tests name any that are missing. [DATA.md](DATA.md) lists the current content in readable form.

`scripts/resume_to_network.py` can draft the file from a PDF, Word or text resume. Check the draft before using it. With `--llm openai` your resume is sent to OpenAI; `--llm ollama` and `--llm none` keep it on your computer.

## What is where

| | |
| --- | --- |
| `index.html` | The page |
| `css/style.css` | Styles, with the palette at the top |
| `js/main.js` | The 3D scene and controls |
| `data/network.json` | The content |
| `scripts/`, `tests/` | Content tools and checks |

Built with Three.js and plain JavaScript. Scripts load only from an allowed list of sites and are checked against a known hash. MIT licence, see [LICENSE](LICENSE).

[Email](mailto:pyaesone.perfect2014@gmail.com) · [LinkedIn](https://linkedin.com/in/pyaesonep) · [GitHub](https://github.com/PyaesoneP) · [Blog](https://dev.to/pyaesonep)
