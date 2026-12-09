# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

from docutils import nodes
from docutils.parsers.rst import Directive
from docutils.parsers.rst.directives.admonitions import BaseAdmonition
from docutils.parsers.rst.roles import set_classes
from sphinx.transforms.post_transforms import SphinxPostTransform

# -- Project information -----------------------------------------------------

project = 'Recipes'
copyright = '2020, Carlo Giacometti'
author = 'Carlo Giacometti'

# The full version, including alpha/beta/rc tags
release = '0.0.1'
version = release


# -- General configuration ---------------------------------------------------

extensions = []

show_authors = True

templates_path = ['_templates']

master_doc = 'index'

html_js_files = [
    'script.js'
]

rst_prolog = """
.. role:: amnt
   :class: amnt
"""

# -- Options for HTML output -------------------------------------------------

html_theme = 'insipid'
html_permalinks_icon = '#'
html_theme_options = {
    'body_centered': True,
    'breadcrumbs': True,
    'left_buttons': ['search-button.html', 'epub-button.html', 'report-issue.html'],
    'show_insipid': False
}

html_static_path = ['_static']


# -- Recipe directives -------------------------------------------------------

class UnboxUntitledAdmonitions(SphinxPostTransform):
    """LaTeX draws an untitled admonition (procedure) with an empty title
    bar; render its contents as plain text instead, as HTML does."""
    default_priority = 200
    builders = ('latex',)

    def run(self):
        for node in list(self.document.findall(nodes.admonition)):
            if not any(isinstance(child, nodes.title) for child in node.children):
                node.replace_self(node.children)


def recipe_box(css_class, title=None, takes_argument=False, needs_content=True):
    """Make an admonition directive with a fixed CSS class.

    ``title`` is the box heading; when ``takes_argument`` is set, the
    directive's argument is formatted into it (``'Makes {}'``).
    """

    class RecipeBox(BaseAdmonition):
        required_arguments = 1 if takes_argument else 0
        optional_arguments = 0

        def run(self):
            set_classes(self.options)
            if needs_content:
                self.assert_has_content()
            node = nodes.admonition('\n'.join(self.content), **self.options)
            self.add_name(node)
            if title:
                text = title.format(*self.arguments)
                textnodes, messages = self.state.inline_text(text, self.lineno)
                title_node = nodes.title(text, '', *textnodes)
                title_node.source, title_node.line = (
                    self.state_machine.get_source_and_line(self.lineno))
                node += title_node
                node += messages
            if 'classes' not in self.options:
                node['classes'] += [css_class]
            self.state.nested_parse(self.content, self.content_offset, node)
            return [node]

    return RecipeBox


MULTIPLY_HTML = '''<input type="number" id="multiplier" placeholder="1" />
<button class="button" role="button" id="multiply-btn">Multiply</button>
<button class="button" role="button" id="reset-btn">Reset</button>
'''


class Multiply(Directive):
    """Insert the amount multiplier controls (HTML builders only)."""

    def run(self):
        return [nodes.raw('', MULTIPLY_HTML, format='html')]


def setup(app):
    app.add_css_file("styles.css")
    app.add_post_transform(UnboxUntitledAdmonitions)
    app.add_directive('ingredients', recipe_box('ingredients', 'Ingredients'))
    app.add_directive('tools', recipe_box('tools', 'Tools'))
    app.add_directive('procedure', recipe_box('procedure'))
    app.add_directive('makes', recipe_box('makes', 'Makes {}',
                                          takes_argument=True,
                                          needs_content=False))
    app.add_directive('multiply', Multiply)


# -- Options for LaTeX output ---------------------------------------------

latex_engine = 'pdflatex'
latex_elements = {
    'papersize': 'a4paper',
    'extraclassoptions': 'openany',
    'releasename': " ",
    'fontpkg': '\\usepackage{amsmath,amsfonts,amssymb,amsthm}',
    'figure_align': 'htbp',
    'pointsize': '10pt',

    'preamble': r'''
        %%% number sections down to 1=section; toc down to 1=section
        \setcounter{secnumdepth}{1}
        \setcounter{tocdepth}{1}

        \usepackage{footnotebackref} %%link at the footnote to go to the place of footnote in the text

        \usepackage{setspace}
        \singlespacing

        %% RO, LE will not work for 'oneside' layout.
        %% Change oneside to twoside in document class
        \usepackage{fancyhdr}
        \pagestyle{fancy}
        \fancyhf{}

        %%% Alternating Header for oneside
        \fancyhead[L]{\ifthenelse{\isodd{\value{page}}}{ \small \nouppercase{\leftmark} }{}}
        \fancyhead[R]{\ifthenelse{\isodd{\value{page}}}{}{ \small \nouppercase{\rightmark} }}

        %%% page number
        \fancyfoot[CO, CE]{\thepage}

        \renewcommand{\headrulewidth}{0.5pt}
        \renewcommand{\footrulewidth}{0.5pt}

        \addto\captionsenglish{\renewcommand{\contentsname}{Table of contents}}

        %%reduce spacing for itemize
        \usepackage{enumitem}
        \setlist{nosep}
    ''',

    'maketitle': r'''
        \pagenumbering{Roman} %%% to avoid page 1 conflict with actual page 1

        \begin{titlepage}
            \centering

            \vspace*{40mm} %%% * is used to give space from top
            \textbf{\Huge {Recipes}}

            \vspace{0mm}

            \vspace{0mm}
            \Large \textbf{{Carlo Giacometti}}

            %% \vfill adds at the bottom
            \vfill
        \end{titlepage}

        \clearpage
        \pagenumbering{roman}
        \tableofcontents
        \clearpage
        \pagenumbering{arabic}

        ''',
    'sphinxsetup': 'hmargin={0.7in,0.7in}, vmargin={1in,1in}, \
        verbatimwithframe=true, \
        TitleColor={rgb}{0,0,0}, \
        HeaderFamily=\\rmfamily\\bfseries, \
        InnerLinkColor={rgb}{0,0,1}, \
        OuterLinkColor={rgb}{0,0,1}',
    'tableofcontents': ' '
}
