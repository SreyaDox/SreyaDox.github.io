Network Design for Oracle AI Database@AWS (Oracle Architecture Center)
======================================================================

**Artifact:** `Network Design with Oracle AI Database@AWS
<https://docs.oracle.com/en/solutions/network-topology-oracle-database-at-aws/index.html>`_.
My name appears in the Acknowledgments.

The work
--------

A network topology solution for Oracle AI Database@AWS. Its topologies
chapter compares eight network designs: default connectivity, transit
VPC, multiple VPCs to one ODB network, one VPC to multiple ODB networks,
multiple VM clusters, and hub and spoke across VPCs, across regions, and
to on-premises.

The SMEs supplied very basic text without use cases. I pushed them for a
use case for each topology and wrote the content myself. Every diagram
in this piece is mine, created iteratively with the subject matter
experts: draft, review against the architecture, correct, repeat until
the diagrams said exactly what the design does.

The SMEs disagreed about feature positioning and diagram details. I
raised the conflicts, set a deadline for feedback, and sought consensus
over email and in meetings. Oracle credits the SMEs as Authors and me as
a Contributor.

Why it matters
--------------

Network topology diagrams fail quietly. A wrong boundary or a missing
path misleads the reader without looking wrong. A piece where every
diagram survived SME review is the cleanest evidence I can offer of
diagramming craft applied to infrastructure content.
