# MST-Based Medical Image Segmentation

## Project Overview

This project demonstrates how **Minimum Spanning Tree (MST)** concepts from **Graph Theory** can be applied to **medical image segmentation and denoising**.

In this implementation, each pixel of a gray-scale CT scan is treated as a **node in a graph**, and edges connect neighboring pixels with weights based on **intensity differences**.
Using a **Kruskal-inspired algorithm**, the image is segmented into meaningful regions while reducing noise.

The project is implemented in **Python** and processes CT scan images of the **pancreas**.

---

## Objective

The main objective of this project is to:

* Apply **graph theory concepts** to real-world medical image processing
* Use **Minimum Spanning Trees (MST)** for image segmentation
* Demonstrate **noise reduction using segment-based averaging**
* Analyze segmentation quality using **evaluation metrics**

---

## Algorithm Used

The segmentation method is based on:

* **Graph Construction**

  * Each pixel is a node
  * Edges connect neighboring pixels
  * Edge weights represent intensity differences

* **Kruskal-based MST Segmentation**

  * Edges are sorted by weight
  * Components merge based on a threshold rule
  * Segments grow until the merging condition fails

* **Segment-based Denoising**

  * Each segment’s pixels are averaged
  * Noise inside segments is reduced

---

## Output Generated

For every CT scan image, the program generates:

1. **Original Image**
2. **MST Segmentation Map**
3. **Denoised Image**
4. **Segment Size Histogram**

These outputs are automatically saved inside the **results** folder.

---

## Project Structure

```
Assignment
│
├── pancreas
│   ├── images (1).jpeg
│   ├── images (2).jpeg
│   ├── images (3).jpeg
│   ├── images (4).jpeg
│
├── results
│   ├── images_1_result.png
│   ├── images_2_result.png
│   ├── images_3_result.png
│   ├── images_4_result.png
│
├── mst_medical_segmentation.py
└── README.md
```

---

## Technologies Used

* Python
* NumPy
* Matplotlib
* scikit-image

---

## Installation

Install the required libraries:

```
pip install numpy matplotlib scikit-image
```

---

## How to Run

1. Place CT scan images inside the **pancreas** folder.
2. Run the script:

```
python3 mst_medical_segmentation.py
```

3. Segmentation outputs will be saved in the **results** folder.

---

## Evaluation Metrics

The program also computes:

* **Number of Segments**
* **Mean Squared Error (MSE)**
* **Peak Signal-to-Noise Ratio (PSNR)**
* **Processing Time**

These metrics help evaluate segmentation and denoising performance.

---

## Applications

This method can be applied to:

* Tumor detection
* Organ segmentation
* Medical image denoising
* Biomedical image analysis

---

## Author

Developed as part of a **Medical Image Processing / Graph Algorithms project** demonstrating the practical use of **Minimum Spanning Trees in computational medicine**.
