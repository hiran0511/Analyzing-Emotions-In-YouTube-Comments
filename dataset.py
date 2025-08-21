import matplotlib.pyplot as plt
import pandas as pd

import seaborn as sns
from io import StringIO



import io
import base64
import numpy as np

def main():
    # Load data (assuming a DataFrame named 'df')
    df = pd.read_csv("comments.csv",encoding='latin-1')
    buffer = StringIO()
    
    df.info(buf=buffer)
    info_str = buffer.getvalue()
    print(info_str)

    df_head = df.head()
    df_html = df_head.to_html(classes='table table-striped', index=False)


    # Sentiment analysis
    sentiment_counts = df['Sentiment'].value_counts()

    # Plotting
    sentiment_counts.plot(kind='pie', autopct='%1.1f%%', labels=['Positive(2)', 'Neutral(1)', 'Negative(0)'], colors=['green', 'orange', 'red'])
    plt.title('Sentiment Distribution')
    plt.ylabel('')
    
        # Add a legend to the graph
    plt.legend()

    # Display the graph
    plt.tight_layout()
        # Save the plot to a bytes buffer
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()

    # Encode the image in base64 to send to the template
    graph = base64.b64encode(image_png).decode('utf-8')

    # Close the plot
    plt.close()

    return info_str, df_html, graph


if __name__ == '__main__':
    main()
