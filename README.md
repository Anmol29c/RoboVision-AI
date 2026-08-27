# 🤖 RoboVision AI

> **Real-time computer-vision perception system for gesture and pose recognition.**

## 🎯 Overview

RoboVision AI explores real-time visual perception using camera input, hand/body landmarks, and machine-learning classification. The project is designed around the idea of translating visual gestures into machine-readable actions.

```text
Camera Input
     ↓
OpenCV / MediaPipe
     ↓
Hand + Pose Landmarks
     ↓
Gesture Classifier
     ↓
Prediction + Confidence
```

## ✨ Highlights

- 🖐️ Hand gesture recognition
- 🧍 Body-pose recognition
- 🎯 Landmark-based feature extraction
- ⚡ Real-time computer-vision workflow
- 🧠 PyTorch-based classification layer
- 📊 Confidence-aware predictions
- 🧩 Architecture suitable for accessibility and interactive applications

## 🛠️ Technology

| Area | Technology |
|---|---|
| Language | Python |
| Computer Vision | OpenCV |
| Landmark Detection | MediaPipe |
| ML | PyTorch |
| Frontend / Web | React / Next.js (project components) |
| Version Control | Git + GitHub |

## 🧠 Model Concept

The gesture pipeline uses hand landmarks as model features. A hand contains **21 landmarks**, each represented with x/y/z coordinates, producing a 63-feature representation for classification.

The project documentation describes a classifier architecture of:

```text
63 → 128 → 64 → 32 → 10
```

This provides a compact path from landmark coordinates to gesture classes.

## 🖐️ Example Gesture Classes

The documented project supports examples such as:

- Peace
- Thumbs Up / Down
- OK
- Fist
- Open Hand
- Rock
- Paper
- Scissors
- Pointing

Body-pose examples include standing, sitting, jumping, lying, and bending.

## 🚀 Local Setup

### Prerequisites

- Python 3.9+
- Node.js 18+ (for the web components)
- Git

### Backend

```bash
cd backend
python -m venv venv
```

**Windows:**

```bash
venv\Scripts\activate
```

Then install dependencies and start the backend according to the repository's current backend entry point.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## 📊 Documented Performance Targets

The project documentation reports target/observed figures including **30+ FPS** real-time processing, **<200 ms CPU latency**, and high recognition accuracy under suitable conditions. These figures depend on hardware, lighting, camera quality, and the evaluation setup.

## 💡 Applications

- ♿ Accessibility and hands-free interfaces
- 🎮 Gesture-based interaction
- 🎓 Interactive education
- 🕹️ Experimental game controls
- 🧪 Computer-vision research and prototyping

## 🗺️ Roadmap

- [x] Hand gesture detection
- [x] Body pose detection
- [x] Real-time processing workflow
- [ ] Custom gesture recording
- [ ] Custom model training UI
- [ ] Mobile implementation
- [ ] GPU optimization
- [ ] Production web deployment

## ⚠️ Limitations

Recognition can be affected by lighting, camera quality, occlusion, partially visible hands, and available compute resources.

## 👨‍💻 Author

**Anmol Chaturvedi**  
AI/ML Developer • Computer Vision • Full-Stack Builder

[GitHub](https://github.com/Anmol29c) • [LinkedIn](https://www.linkedin.com/in/anmol-chaturvedi-a911b5413/)

---

⭐ If you find the project useful, consider starring the repository.