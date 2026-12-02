# CapCut Cloud Browser — Kaggle notebook

[**Open this notebook in Kaggle**](https://www.kaggle.com/notebooks/welcome?src=https://github.com/evilheart660-blip/agent-multi-skill/blob/main/tools/capcut-cloud-browser/kaggle_capcut_desktop.ipynb)

## Setup
1. Open the Kaggle import link above and sign in.
2. In Notebook settings, enable **Internet** and select **GPU accelerator** if your account has it available.
3. Run the notebook cells in order. When the **Keep the cloud session active** cell starts, leave it running and keep the Kaggle tab open.
4. The notebook prints a temporary remote desktop URL and two randomly generated passwords. Keep them private.
5. Open the URL on your phone, enter the HTTP password, then the VNC password. Use Brave to sign in to CapCut yourself.
6. Run the WebGL2 check cell and inspect the renderer result. Interrupt the keep-alive cell only when finished, then run cleanup.

## Important limits
- This is a temporary Kaggle notebook session, not a permanent 24/7 VM. Kaggle can stop idle sessions or impose runtime/accelerator quotas.
- The browser profile persists only on the current runtime disk. It is not guaranteed to survive a stopped/recycled session.
- The notebook attempts an NVIDIA-backed Xorg display when an NVIDIA GPU is assigned; otherwise it falls back to Xvfb/software rendering.
- A WebGL2 context does not guarantee CapCut accepts the browser, enables its editor, or supports smooth editing/export.
- Never paste CapCut passwords, OTPs, cookies, or tokens into notebook cells or logs. Sign in manually in the remote browser.
- This notebook uses a temporary localhost.run SSH tunnel. Its URL changes each session.

The private working copy and CI probe remain in the `sandbox` repository under `projects/capcut-cloud-browser/`.
