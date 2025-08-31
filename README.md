🪄 Invisibility Cloak using OpenCV

This project implements the famous **Harry Potter-style Invisibility Cloak** using Python and OpenCV.  
By detecting a specific color (red cloak by default), the system replaces it with the pre-captured background, creating an invisibility illusion in real-time.

---

🎥 Demo

Here’s how it looks in action:

![Invisibility Cloak Demo](output.gif)  


---

🚀 Features
- Real-time background replacement using webcam
- Works with red-colored cloth (configurable to other colors)
- Noise removal for smooth masking
- Saves the final output as **MP4 video**
- Simple and lightweight (runs on CPU, no GPU required)

---

🛠️ Tech Stack
- **Language:** Python 3.x  
- **Libraries:** OpenCV, NumPy  

---

📦 Installation

Clone this repository:
```bash
git clone https://github.com/YourUsername/Invisibility-Cloak.git
cd Invisibility-Cloak
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

▶️ Usage

Run the script:

```bash
python invisibility_cloak.py
```

* Move out of the frame when it says **"Capturing background..."**
* After 2–3 seconds, the program starts detecting your cloak
* Press **ESC** to exit

---

⚙️ Configuration

* Change the **color detection range** in HSV inside the code if you want a different cloak color:

```python
LOWER_RED1 = np.array([0, 120, 70])
UPPER_RED1 = np.array([10, 255, 255])
LOWER_RED2 = np.array([170, 120, 70])
UPPER_RED2 = np.array([180, 255, 255])
```

* Output video is saved as `invisibility_cloak.mp4`.

---

📁 Project Structure

```
Invisibility-Cloak/
│── invisibility_cloak.py     # Main code
│── requirements.txt          # Python dependencies
│── README.md                 # Project documentation
│── demo.gif                  # Demo animation (to be added)
│── .gitignore
```

---

🌍 Real-World Applications

Although this project is a fun Harry Potter-inspired demo, the **underlying technology of background subtraction and color segmentation** has many practical applications:

1. **Virtual Backgrounds in Video Conferencing**

   * Used in Zoom, MS Teams, and Google Meet to replace or blur backgrounds.

2. **Augmented Reality (AR) Filters**

   * Face masks, object overlays, and AR effects in apps like Instagram and Snapchat.

3. **Green Screen Technology in Movies**

   * Used in VFX to replace backgrounds with CGI or scenic visuals.

4. **Surveillance & Security Systems**

   * Detecting objects, motion tracking, and intruder detection.

5. **Sports Broadcasting**

   * Highlighting players or replacing stadium ads with digital ads in real-time.

6. **Healthcare**

   * Background isolation for better telemedicine experiences.

---

📌 Future Improvements

* Allow dynamic color selection using a color picker
* Add support for multiple cloaks/colors
* Build a GUI interface

---

🙌 Acknowledgements

* Inspired by **Harry Potter’s Invisibility Cloak** 🧙‍♂️✨
* Built using **OpenCV-Python**

---

👤 Author

**Akshat Sharma**  
📧 Email: [ak.akshat04@gmail.com](mailto:ak.akshat04@gmail.com)  
📌 B.Tech CSE (AI & ML) – 4th Year
