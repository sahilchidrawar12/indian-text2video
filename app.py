import gradio as gr, os
from subprocess import Popen, PIPE
def gen(prompt):
    p=Popen(["python","scripts/generate_final.py"], stdout=PIPE, stderr=PIPE)
    out,err=p.communicate()
    return "outputs/final_demo.mp4"
demo=gr.Interface(fn=gen, inputs="text", outputs="video", title="Indian Text2Video Demo")
if __name__=="__main__":
    demo.launch()
