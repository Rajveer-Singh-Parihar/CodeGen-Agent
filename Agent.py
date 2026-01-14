# warning controls
import warnings
warnings.filterwarnings("ignore")


from helper import load_env
load_env()

from demos import coding_agent_demo_ui

coding_agent_demo_ui()



