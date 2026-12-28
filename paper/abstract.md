# Cybernetic AI through Dual-Ended Graph Governance: Bounding Language-Model Agents Between Knowledge Graphs and Stratified Task Hierarchies

Version 7, December 28, 2026. Document CAI-PAPER-07. Revision of CAI-PAPER-06.

Author: Jonny Dubowsky, Sense Collective (jonny@sensecollective.org)

## Abstract

Language-model agents can state unsupported facts, skip required steps, and change shared records without a trace. This work describes dual-ended graph governance, a design pattern that bounds a generative model on both sides. Knowledge graphs on the input side determine what the model may read, and a stratified task-dependency graph on the output side determines what it may do. The design follows the cybernetic account of regulation, in which a regulator needs a model of the system it regulates and enough variety to match the disturbances it meets.

The pattern is specified as a closed loop of five stages: sensing, external memory, schema-checked transformation, human review with signed provenance, and release. Perceptagon is the sensing hardware. It comprises Arduino code libraries for sensor nodes, application integration on Raspberry Pi and other single-board computers, and publish and subscribe transport of readings. It also covers calibration, including remote calibration with field researchers and government agencies. Each user's Dynamic Knowledge Repository (DKR) holds their Totem Persona data and all of their knowledge graphs. Totem is the provenance software that records what each statement is, who confirmed it, and under what capability-attenuated authority. An open watershed-monitoring curriculum with a public stream dataset is the educational case, and ShurIQ is a commercial deployment in market intelligence.

Three results are reported. First, index equations inferred from the public records of the UConn CLEAR Local Watershed Assessment Tool reproduce the stored combined index within 0.01 for 97.4% of 4,363 Connecticut local basins. Second, the published basin record is given for each of 18 access points on the Norwalk River Valley Trail, in a region of 79 scored basins. Of the 18, 12 lie in Mitigation basins and 6 in Recovery basins. Third, the implementation status is stated, with the parts a reader can inspect kept apart from author-reported tests (45 passing workspace tests in `totem-rs`; 84 integration runs with 458 assertions in FAIRStation).

The work is a design and a case study. It does not test whether human review improves the accuracy of the record, and it does not compare the architecture with a baseline. Until classroom readings are available, the station layer uses published data from the U.S. Geological Survey continuous water-quality monitor at trail access point 02.

**Keywords:** cybernetic AI; dual-ended graph governance; knowledge graphs; retrieval-augmented generation; append-only signed provenance; nanopublications; hierarchical task abstraction; second-order cybernetics; citizen science; watershed condition assessment
