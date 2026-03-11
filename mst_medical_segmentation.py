import os
import numpy as np
import matplotlib.pyplot as plt
from skimage import io, color
from collections import defaultdict
import time
import math

# =============================
# UNION FIND
# =============================
class UnionFind:

    def __init__(self, size):
        self.parent = np.arange(size)
        self.size = np.ones(size)
        self.max_weight = np.zeros(size)

    def find(self, i):
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, a, b, weight):

        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]

        self.max_weight[root_a] = max(
            self.max_weight[root_a],
            self.max_weight[root_b],
            weight
        )


# =============================
# GRAPH CONSTRUCTION
# =============================
def build_graph(image):

    rows, cols = image.shape
    edges = []

    for i in range(rows):
        for j in range(cols):

            u = i * cols + j

            if j + 1 < cols:
                v = i * cols + (j + 1)
                weight = abs(float(image[i,j]) - float(image[i,j+1]))
                edges.append((weight, u, v))

            if i + 1 < rows:
                v = (i + 1) * cols + j
                weight = abs(float(image[i,j]) - float(image[i+1,j]))
                edges.append((weight, u, v))

    return edges


# =============================
# SEGMENTATION
# =============================
def segment_image(image, k=500):

    rows, cols = image.shape
    num_pixels = rows * cols

    edges = build_graph(image)
    edges.sort(key=lambda x: x[0])

    uf = UnionFind(num_pixels)

    for weight, u, v in edges:

        root_u = uf.find(u)
        root_v = uf.find(v)

        if root_u == root_v:
            continue

        tau_u = k / uf.size[root_u]
        tau_v = k / uf.size[root_v]

        if weight <= min(
            uf.max_weight[root_u] + tau_u,
            uf.max_weight[root_v] + tau_v
        ):
            uf.union(root_u, root_v, weight)

    return uf


# =============================
# DENOISING
# =============================
def denoise_image(image, uf):

    rows, cols = image.shape

    denoised = np.zeros_like(image)
    labels = np.zeros((rows, cols), dtype=int)

    segment_sum = defaultdict(float)

    for i in range(rows):
        for j in range(cols):

            idx = i * cols + j
            root = uf.find(idx)

            labels[i, j] = root
            segment_sum[root] += image[i, j]

    for i in range(rows):
        for j in range(cols):

            root = int(labels[i, j])
            denoised[i, j] = segment_sum[root] / uf.size[root]

    return denoised, labels


# =============================
# METRICS
# =============================
def calculate_metrics(original, denoised, labels):

    num_segments = len(np.unique(labels))

    mse = np.mean((original - denoised)**2)

    if mse == 0:
        psnr = float('inf')
    else:
        psnr = 20 * math.log10(255.0 / math.sqrt(mse))

    return num_segments, mse, psnr


# =============================
# SAVE VISUALIZATION
# =============================
def save_results(original, labels, denoised, name):

    fig, axs = plt.subplots(2,2, figsize=(12,10))

    axs[0,0].imshow(original, cmap='gray')
    axs[0,0].set_title("Original CT Scan")
    axs[0,0].axis("off")

    axs[0,1].imshow(labels, cmap='nipy_spectral')
    axs[0,1].set_title("MST Segmentation")
    axs[0,1].axis("off")

    axs[1,0].imshow(denoised, cmap='gray')
    axs[1,0].set_title("Denoised Image")
    axs[1,0].axis("off")

    unique, counts = np.unique(labels, return_counts=True)

    axs[1,1].hist(counts, bins=40)
    axs[1,1].set_title("Segment Size Histogram")

    plt.suptitle(name)
    plt.tight_layout()

    output_path = os.path.join("results", name + "_result.png")

    plt.savefig(output_path)
    plt.close()


# =============================
# MAIN
# =============================
if __name__ == "__main__":

    print("\nInitializing MST Medical Image Segmentation\n")

    dataset_path = "./pancreas"

    results_folder = "results"
    os.makedirs(results_folder, exist_ok=True)

    image_paths = []

    for file in os.listdir(dataset_path):

        if file.lower().endswith((".png",".jpg",".jpeg")):
            image_paths.append(os.path.join(dataset_path,file))

    print("Total Images Found:", len(image_paths))


    for path in image_paths:

        print("\nProcessing:", path)

        image = io.imread(path)

        if len(image.shape) == 3:
            image = color.rgb2gray(image)

        image = image * 255

        start = time.time()

        uf = segment_image(image, k=500)

        denoised, labels = denoise_image(image, uf)

        end = time.time()

        segments, mse, psnr = calculate_metrics(image, denoised, labels)

        print("Segments:", segments)
        print("MSE:", round(mse,2))
        print("PSNR:", round(psnr,2))
        print("Time:", round(end-start,2), "seconds")

        name = os.path.splitext(os.path.basename(path))[0]

        save_results(image, labels, denoised, name)

    print("\nAll results saved in 'results' folder.")