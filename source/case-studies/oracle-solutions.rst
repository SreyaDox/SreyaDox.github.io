Solution Architectures Published (Oracle Architecture Center)
=============================================================

The four solutions below are published on the Oracle Architecture
Center. Two of them, Multicloud Private Connectivity and Video
Knowledge with AI Agents, were produced with an internal AI authoring
workflow I built; the HPC and AI platform and the network design were
not. The workflow itself is internal to Oracle; its public analog is
the :doc:`SwiftPay DITA workflow <swiftpay-dita-workflow>`, which
demonstrates the same design openly.

.. toctree::
   :maxdepth: 1

   multicloud-connectivity
   hpc-platform
   video-knowledge-agents
   network-topology

How each piece is produced
--------------------------

- **Diagrams:** I create architecture diagrams using an AI skill i built in Figma and finish it by hand. 
  The diagram skill saves me time by searching for relevant Oracle's brand icons, using the standards and diagram templates from the Figma library, and generating the final diagram draft. This makes it quick and easy to build architecture
  diagrams from our library components in Oracle's branding style and
  standards.
- **Review:** I review SME source content manually and also using workflow. The workflow is designed to review the diagram and content to find gaps in the content.
- **DITA generation:** for those two pieces, the DITA AI workflow generates
  the source and checks it against Oracle's style guide,
  terminology, and policies, runs tests and validations, stages it for manual review.
- **Authoring and publishing:** I author the reviewed DITA in Oxygen
  and publish to the Architecture Center.

AI skills and workflow accelerate the mechanical steps; creating DITA topics, maps, organizing the map and TOC, and running DITA-OT validations, style and term checks. I perform final editorial
reviews and work with the SMEs to ensure the publication is accurate before publishing.

