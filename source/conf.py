project = "Sreya Dutta"
author = "Sreya Dutta"
copyright = "2026, Sreya Dutta"

extensions = []

html_theme = "furo"
# No dash or em dash here: Furo appends this to each page title with its
# own " - " separator, so punctuation inside it collides in the <title>.
html_title = "Sreya Dutta's Career Portfolio"
html_static_path = ["_static"]
html_css_files = [
    "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:wght@500;600;700&display=swap",
    "custom.css",
]

# Colors follow bloominggardenadventures.com: forest green, sage, a warm
# off-white page, and terracotta for emphasis.
html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#235c45",
        "color-brand-content": "#235c45",
        "color-background-primary": "#faf9f5",
        "color-background-secondary": "#e6f0e6",
        "color-background-hover": "#e6f0e6",
        "color-background-border": "#d9e8d9",
        "color-sidebar-background": "#f1f5ee",
        "color-sidebar-item-background--hover": "#d9e8d9",
        "color-foreground-primary": "#212c26",
        "color-foreground-secondary": "#64756d",
        "color-link": "#235c45",
        "color-link--hover": "#f08c47",
        "color-link-underline": "#97b894",
        "color-link-underline--hover": "#f08c47",
        "color-highlight-on-target": "#fbe7d6",
    },
    "dark_css_variables": {
        "color-brand-primary": "#97b894",
        "color-brand-content": "#97b894",
        "color-background-primary": "#18211c",
        "color-background-secondary": "#212c26",
        "color-background-hover": "#2a372f",
        "color-background-border": "#34443a",
        "color-sidebar-background": "#141b17",
        "color-foreground-primary": "#e8ece6",
        "color-foreground-secondary": "#a3b2a8",
        "color-link": "#97b894",
        "color-link--hover": "#f08c47",
        "color-link-underline": "#4a6b58",
        "color-link-underline--hover": "#f08c47",
    },
}

# Copied verbatim to the site root. Holds llms.txt, which scripts/
# check_llms_txt.py keeps in sync with the case studies.
html_extra_path = ["_extra"]

exclude_patterns = ["_build"]

# Oracle's docs site sometimes rejects automated requests; the linkcheck
# job stays useful for everything else.
#
# Medium returns 403 to every automated request, so its links always fail
# linkcheck even though they resolve fine in a browser. Ignoring them
# keeps the report free of known false positives. If the whole report is
# noise, nobody reads it.
linkcheck_ignore = [
    r"https://.*\.?medium\.com/.*",
]

# DITA spec links are deliberately unversioned so they keep pointing at
# the current spec as new versions ship. dita-lang.org 301s those to the
# versioned path, which is correct behaviour, not a broken link. Allow
# just that redirect rather than ignoring the host, so a genuinely dead
# DITA link still gets reported.
linkcheck_allowed_redirects = {
    r"https://dita-lang\.org/dita/.*": r"https://dita-lang\.org/\d+\.\d+/dita/.*",
}

linkcheck_timeout = 15
