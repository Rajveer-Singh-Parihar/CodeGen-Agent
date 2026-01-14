import matplotlib.pyplot as plt
import numpy as np

def draw_emoji():
    """
    Draws a yellow smiley face emoji using matplotlib.
    """
    fig, ax = plt.subplots(figsize=(6, 6))
    
    # 1. Face (Yellow Circle)
    face = plt.Circle((0.5, 0.5), 0.4, color='gold', zorder=1)
    ax.add_artist(face)
    
    # 2. Eyes (Black Ellipses)
    left_eye = plt.Circle((0.35, 0.65), 0.05, color='black', zorder=2)
    right_eye = plt.Circle((0.65, 0.65), 0.05, color='black', zorder=2)
    ax.add_artist(left_eye)
    ax.add_artist(right_eye)
    
    # 3. Mouth (Smile using an Arc)
    # Theta1 and Theta2 control the start/end angles of the arc
    mouth = matplotlib.patches.Arc((0.5, 0.5), 0.5, 0.3, theta1=200, theta2=340, 
                                   color='black', linewidth=3, zorder=2)
    ax.add_patch(mouth)

    # Set limits and hide axes
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')
    
    plt.title("Matplotlib Emoji", fontsize=20)
    plt.show()

import matplotlib.patches

if __name__ == "__main__":
    try:
        draw_emoji()
        print("Emoji drawn successfully!")
    except ImportError:
        print("Matplotlib is not installed. Please run: pip install matplotlib")
