# StyleForge AI — Neural Style Transfer with AdaIN

A deep learning web application that performs arbitrary real-time **Neural Style Transfer** using **Adaptive Instance Normalization (AdaIN)**. Built with PyTorch and Flask, it lets users blend any content image with any artistic style reference and control the stylization intensity interactively.

---

## Features

- **Arbitrary Style Transfer:** Apply any painting, sketch, or artistic texture to your photos without retraining per style.
- **Adjustable Style Strength ($\alpha$):** Fine-tune the balance between the original content and the target style using an interactive `0.0`–`1.0` slider.
- **Instant Image Previews:** Preview both content and style images before running inference.
- **One-Click Download:** Save generated stylized artworks directly from the browser.
- **Modern Dark UI:** Responsive Bootstrap 5 interface with an interactive particle background, examples showcase, and FAQ section.

---

## Tech Stack

- **Deep Learning:** PyTorch, Torchvision, Pillow (PIL)
- **Backend:** Python, Flask, Flask-WTF, WTForms, Werkzeug
- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5, Font Awesome

---
