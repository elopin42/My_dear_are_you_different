---
name: off
description: Stops the neurodivergent mode for the rest of the session. Claude goes back to its usual way of answering.
disable-model-invocation: true
---

# Neurodivergent mode: off

The neurodivergent mode is now off for the rest of this session. From the next request on, answer the usual way, without any of the instructions from `/neurodivergent:mode`.

Confirm in one short sentence, in the user's language, that the mode is off. If the user wrote a question after the command, answer it the usual way.

To turn the mode back on, the user runs `/neurodivergent:mode` again.
