# First simulation — desktop walkthrough

## 1. Prepare

Install upstream GAMA Desktop from https://gama-platform.org/download. Clone the repository (Git required):

```sh
git clone https://github.com/Hybrismannen/Gama.git
cd Gama
git rev-parse HEAD
```
Record the revision. Main is the bounded development baseline; do not assume candidate studio files are merged. Desktop UI labels may differ by upstream version; consult upstream documentation if import options differ.

## 2. Open the model

In GAMA, create/select a workspace and import or open the GAML file `models/service_capacity.gaml` using the available workspace model/project import. Main does not contain the candidate branch's .project metadata. If necessary create a GAMA project and copy the model into its models directory; record that copy and do not treat it as a live Git checkout. Open the file, check compilation diagnostics and launch the GUI experiment named `service`.

## 3. Run a baseline

Set Population=60, Capacity=12, Demand probability=0.30. Start the experiment using the GUI run control, use step/pause as appropriate, observe 20 cycles and record settings. A GUI run is exploratory; use headless reference for fixed-seed replay. Monitors: requested and served in the cycle; backlog; total_requests; total_served.

## 4. Compare a scenario

Reset/relaunch from the initial state, keep population and probability constant, change capacity to 24 and run the same horizon. Compare backlog and cumulative service. Do not treat different random GUI runs as a controlled seed comparison. The balance total_requests - total_served = backlog should hold; served should not exceed capacity. These are hypothetical agents and service units, not observed municipal activity.

## 5. Continue

[Headless fixed-seed reference](toolchain.md) · [Q&A](qa.md) · [Model source](../../models/service_capacity.gaml). Stop if diagnostics contain engine errors even if monitors look plausible. This guide is source-derived; exact current Mac GUI steps have not been independently rerun for this change.
