# SP17: нарезка вопроса из зала через общий трекинг-скрипт.
# python3 -I tools/cut.py TALK a_all.wav wQAabs.json assets
import sys,subprocess,os
SEGS="[(2705.19,2713.52),(2729.66,2731.50),(2804.82,2806.32),(2785.89,2804.76),(2809.20,2822.37),(2822.37,2822.87)]"
subprocess.run([sys.executable,'-I',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../instagram/edits/tools/cut_qa.py'),*sys.argv[1:5],SEGS],check=True)
