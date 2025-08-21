from DBConfig import DBConnection

import matplotlib.pyplot as plt
import io
import base64
import numpy as np

def generate():
        
    db = DBConnection.getConnection()
    cursor = db.cursor()

    # Query to select the data
    cursor.execute("SELECT * FROM evaluations")

    # Fetch all rows from the result
    rows = cursor.fetchall()

    # Create lists for each column
    algorithms = []
    acc = []
    prec = []
    rec = []
    f1 = []

    # Populate the lists
    for row in rows:
        algorithms.append(row[0])
        acc.append(float(row[1]))
        prec.append(float(row[2]))
        rec.append(float(row[3]))
        f1.append(float(row[4]))

    # Close the connection
    cursor.close()
    db.close()

    # Plotting the graph
    plt.figure(figsize=(10, 6))

    # Setting up bar width and positions
    bar_width = 0.2
    positions = range(len(algorithms))

    # Plot each performance metric with different colors
    plt.bar(positions, acc, width=bar_width, label="Accuracy", color='#cc00ff')
    plt.bar([p + bar_width for p in positions], prec, width=bar_width, label="Precision", color='#99ffff')
    plt.bar([p + 2 * bar_width for p in positions], rec, width=bar_width, label="Recall", color='#0099ff')
    plt.bar([p + 3 * bar_width for p in positions], f1, width=bar_width, label="F1-Score", color='#0033ff')

    # Adding labels and title
    plt.xlabel('Algorithms')
    plt.ylabel('Performance Metrics')
    plt.title('Algorithm Performance Comparison')

    # Set x-axis labels
    plt.xticks([p + 1.5 * bar_width for p in positions], algorithms)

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

    return graph


    
if __name__ == '__main__':
    generate()