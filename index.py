!pip install -q gradio pandas seaborn matplotlib openpyxl

import gradio as gr
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import io
import os

def process_excel(file):
    try:
        df = pd.read_excel(file.name)
        df['action_labels'] = df['action_labels'].astype(str)
        df_exp = df.assign(action_labels=df['action_labels'].str.split(';')).explode('action_labels')

        plt.figure(figsize=(12, 8))
        sns.countplot(data=df_exp, y='animal_name', hue='action_labels', order=df_exp['animal_name'].value_counts().index)
        plt.title("Animal Activity Frequency")
        plt.tight_layout()

        output_path = "/tmp/graph.png"
        plt.savefig(output_path)
        plt.close()
        return output_path
    except Exception as e:
        return f"Error: {str(e)}"

app = gr.Interface(fn=process_excel,
                   inputs=gr.File(label="Upload Excel File"),
                   outputs=gr.Image(type="filepath"),
                   allow_flagging="never")

app.launch(share=True)
