# Deployment guide

The supported demonstration target is a fresh Colab session with internet access to install dependencies and retrieve model weights. No API key is required. For a local Python 3.12 environment, install dependencies, the spaCy model and VADER lexicon as shown in the README.

Set N_TOPICS and input filenames in config/settings.py before creating a customized notebook bundle. Keep the aligned coverage index in memory for each conversation session. For multiple users, instantiate a new conversation for each user and isolate export paths per session before enabling concurrent use. Store only licensed excerpts and keep raw input CSVs out of public commits.

Before presenting, run all notebook cells, record tested runtime and metrics, and save a copy of the source-attributed demo outputs.
