# OSchema contract

**The pictures on this page are made from the schemas themselves, so they always fit the code.**

Every space, session, view mutation, and SSE stream exposed by `hfreeflow --server` is defined in `services/blood_freeflow/oschemas/` and compiled into `server/gen/` by `hoschema`. The vector diagrams below are rendered directly from the live `.oschema` files at build time across both domains (`space` and `session`).

!!oschemas path:../../services/blood_freeflow/oschemas order:space,session name:'OSchema Contract'
