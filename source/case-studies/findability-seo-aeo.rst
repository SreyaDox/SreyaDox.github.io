Findability by Design: SEO and AEO at the Oracle Architecture Center
=====================================================================

**Artifact:** `Oracle Architecture Center
<https://docs.oracle.com/solutions/>`_ reference architectures and
solution playbooks, several of which name me in their Acknowledgments.

The problem
-----------

Solution content only earns its cost if the people who need it can find
it. Architecture Center content competes for attention against vendor
blogs, partner posts, and general search results, and the reader is
usually mid-problem: they have a specific architecture question and no
patience for a landing page that answers a different one.

The usual failure is publishing a large, well-written document that
ranks for nothing in particular, because it is one URL trying to be
about eight topics at once.

What we did
-----------

Findability is written into our content standards. The search decisions
live in the DITA templates and the authoring guidance, so a writer
following the standard produces findable content by default, rather
than working toward traffic targets handed to the team by marketing
after the fact. I authored the content design and modular structure
guidance the Architecture Center runs on, developed with marketing and
aimed at organic search traffic. The property carries over 1 million
page views a year across 680 live publications.

I led content strategy for the Architecture Center team, including
partnering with presales, sales, and SME partner teams so that the value
of documentation and its contribution to sales revenue is part of the
strategy. The strategy for my AI authoring workflow evolved from it.

**Structure that produces addressable content.** The DITA templates for
reference architectures and solution playbooks are modular. Each
content piece publishes to its own URL under a common basepath, so a
solution is not a single monolithic page but a set of individually
addressable topics. That means a search engine has something specific
to rank for a specific query, and a reader lands on the piece that
answers their question rather than on a document containing it.

**Aliases and titles authored for search.** The publication alias sets
the slug at the end of that basepath. We treat it as a search decision
and write it deliberately, not as a byproduct of whatever the file is
named. Titles follow the SEO conventions in the same standard. The
title and the URL are the two lines a reader sees in a search result
before deciding whether to click, so neither is left to inherit its
wording from somewhere else.

**Metadata used deliberately.** DITA's ``<shortdesc>``, wrapped in
``<abstract>``, is what summarizes each publication to the search
engine. Writing that element well is search work: it is the summary
that gets surfaced, and it is authored as part of the topic rather
than bolted on as a meta tag afterward.

**The diagram placed where search can see it.** Each publication puts
its architecture diagram high in the content, which is what gets the
image into the search result preview. That raises impressions and
click-throughs, and it lets a reader see the shape of the architecture
before clicking, so the people who arrive are the ones who wanted this
architecture.

**Coordinated amplification.** Marketing stakeholders led timed PR
announcements linking to the published content, reinforced by LinkedIn
and social promotion. Modularity made this more effective, not less,
because a campaign could point at exactly the relevant topic.

**Measurement.** I am the metrics point of contact for our content,
using Adobe Analytics and Oracle Analytics Cloud to evaluate
performance, map friction points in content journeys, and publish
dashboards that connect content to adoption, sales enablement, and
revenue. I use traffic and other analytics data to make decisions and to
help SMEs and partners prioritize how to structure content for SEO and
user benefit. Findability is a claim you can check, so I check it.

From SEO to AEO
---------------

The same properties that made this content rank now make it usable to
answer engines and agents, which is the more interesting half.

Modular topics with clean URLs are already chunked at a sensible
boundary, so a retrieval system does not have to guess where one idea
ends. Because each published page maps to a concept or task topic in
DITA, the page-level chunk a retrieval system would take *is* the
authored topic, which is the alignment that
:doc:`chunking research keeps finding works <../dita-and-retrieval>`,
arrived at here as a side effect of structured authoring rather than as
an AI design decision. A well-authored ``<shortdesc>`` then acts as a
precision anchor, helping retrieval select the right topic before the
model reads the body.

Semantic markup goes further than retrieval, into execution. DITA
distinguishes a ``<uicontrol>`` from a code phrase from a command from
a variable, and those are different kinds of thing to act on. When an
agent reads "click **Save**" as marked-up UI control rather than as
bolded prose, the action target is explicit rather than inferred. An
agent executing a procedure needs to know which token is a button,
which is a literal command to run, and which is a placeholder the user
must substitute. Markup that already encodes those distinctions gives
that away for free.

Why it matters
--------------

Documentation findability and machine-readability turn out to be the
same engineering problem approached from two directions. Structure the
content into addressable, semantically explicit pieces and you get
search ranking, retrieval precision, and agent execution from one body
of work.

The corollary is that this is not a formatting preference. Content that
is one long page of undifferentiated prose is hard to rank, hard to
retrieve against, and ambiguous to act on, and no amount of promotion
downstream fixes a structural problem upstream.
