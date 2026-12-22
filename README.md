# Digikala Treasure Hunt 🔎

<p align="center">
  <img src="assets/banner.png" alt="Digikala Treasure Hunt Dataset Banner" width="100%">
</p>

<p align="center">
  <b>An unlabeled image dataset collected during Digikala's November 2026 Black Friday Treasure Hunt.</b>
  <br>
  Exploring digital image processing, CAPTCHA-like character recognition, and the security of visual challenge mechanisms.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Images-7%2C963-blue?style=flat-square" alt="Images">
  <img src="https://img.shields.io/badge/Resolution-480×480-informational?style=flat-square" alt="Resolution">
  <a href="https://developers.google.com/speed/webp"><img src="https://img.shields.io/badge/Format-WebP-green?style=flat-square" alt="Format"></a>
  <img src="https://img.shields.io/badge/Labels-Unlabeled-orange?style=flat-square" alt="Labels">
</p>

---

## 📖 Overview

During the Black Friday event in Iran, [Digikala](https://www.digikala.com) in **November 2026**, one of the country's largest online retailers, organized a treasure hunt challenge.

At specific times throughout the event, specially generated images were inserted among the regular product images of selected product categories.

Each image contained a **six-character code** that participants were expected to identify and submit through a dedicated field on the website to win special prizes and discounts.

The challenge was relatively simple in concept but interesting from a computer vision perspective: **extracting a short alphanumeric code from an image containing deliberately introduced visual noise**.

This repository contains a collection of images gathered from that event, providing an opportunity to investigate the underlying image generation mechanism and experiment with image processing and character recognition techniques.

## 📊 Dataset Information

| Property | Description |
| --- | --- |
| **Event date** | November 2026 |
| **Dataset size** | 7,963 images |
| **Image resolution** | 480 × 480 pixels |
| **Image format** | [WebP](https://developers.google.com/speed/webp) (`.webp`) |
| **Color space** | RGB |
| **Labels** | None |
| **Classes** | None |
| **Organization** | Flat directory |
| **Filename convention** | Sequential, zero-padded integers |

All images are stored in a single directory. The dataset does **not** define classes, categories, or labels based on the visual appearance of the images.

### Dataset Structure

```text
digikala-treasure-hunt/
│
├── images/
│   ├── 0001.webp
│   ├── 0002.webp
│   ├── ...
│   └── 7963.webp
│
├── assets/
│   ├── banner.png
│   └── ...
│
├── metadata.csv
├── README.md
└── LICENSE
```

> **Note:** The `assets/` directory is intended for README illustrations and documentation images. It is **separate** from the actual dataset.

### Metadata

The dataset includes a metadata file (`metadata.csv`) that preserves the relationship between the sequentially renamed images and their original filenames and product identifiers.

Each row corresponds to **one image** in the dataset.

| Column | Description |
| --- | --- |
| `filename` | The current sequential filename in the `images/` directory (e.g., `0001.webp`). |
| `original_filename` | The original filename of the image before renaming (e.g., `21901518_02.webp`). |
| `product_id` | The identifier of the Digikala product associated with the image (e.g., `21901518`). |
| `image_position` | The image's original position in the product's image collection (e.g., `2` for `21901518_02.webp`). |

This metadata allows users to trace each image back to its original product identifier and filename without changing the dataset's flat directory structure.

## 🖼️ Visual Characteristics

The challenge images share a consistent overall structure, although their visual appearance changed during the event.

Each image contains **exactly six characters** arranged in **two rows**, with **three characters per row**.

The first row always starts with `DK`, representing Digikala. Its third character, followed by the three characters in the second row, forms the remaining four characters of the code.

The variable characters can be uppercase English letters (`A-Z`), digits (`0-9`), or one of the following special characters:

```text
#  $  %  &  +  ?
```

The two rows must be concatenated from **left to right**, with the first row preceding the second row, to reconstruct the complete six-character code.

### Image Variations

Two main visual variations were observed during the competition.

#### 1. Initial Variation

- The dark background is filled with dense vertical grey stripes.
- Each **white** character is built from horizontal segmented bars.
- Small **red** smile/crescent symbols are scattered around.
- The vertical stripes and red symbols fragment character edges and confuse extraction.

<div style="text-align: center; padding-top: 10px;">
    <img src="images/0006.webp" alt="Initial image variation"
         style="min-width: 120px; max-width: 240px; height: auto;">
    <p><em>Figure 1: An example of the initial image variation.</em>
       [<a href="./images/0006.webp">0006.webp</a>]</p>
</div>

#### 2. Later Variation

- The dark background is filled with dense vertical grey stripes.
- Each **red** character is built from horizontal segmented bars.
- Small **black** smile/crescent symbols are scattered around.
- The vertical stripes and dark symbols fragment character edges and confuse extraction.

<div style="text-align: center; padding-top: 10px;">
    <img src="images/0002.webp" alt="Later image variation"
         style="min-width: 120px; max-width: 240px; height: auto;">
    <p><em>Figure 2: An example of the later image variation.</em>
       [<a href="./images/0002.webp">0002.webp</a>]</p>
</div>

## 🎯 The Challenge: Find the Valid Codes

Not every generated code was eligible for the competition.

The objective was to find a six-character code that **did not contain any special characters**.

Since every valid code starts with `DK`, its validation rule can be expressed using the following [regex](https://en.wikipedia.org/wiki/Regular_expression):

```regex
^DK[A-Z0-9]{4}$
```

In other words:

- The first two characters must be `DK`.
- The remaining four characters must consist exclusively of **uppercase English letters or digits**.
- None of the following characters are allowed:

```text
#  $  %  &  +  ?
```

Finding these valid codes among thousands of noisy images is an interesting computer vision challenge.

**Can you find the rare images containing valid codes in this dataset?**

You are invited to explore the dataset, develop your own image processing pipeline, extract the characters, and identify the images that satisfy the validation condition.

## 🔬 Digital Image Processing & Character Extraction

These images provide an interesting opportunity to apply **classical digital image processing** techniques before considering more advanced OCR or deep learning approaches.

Despite their [CAPTCHA](https://en.wikipedia.org/wiki/CAPTCHA)-like appearance, the images have a relatively consistent structure: **fixed resolution**, a **known number of characters**, and **predictable character positions**.

A possible processing pipeline is outlined below.

### 1. Image Preprocessing

The first step is to prepare the image for further analysis.

Potential techniques include:

- Color space conversion (RGB, [HSV](https://en.wikipedia.org/wiki/HSL_and_HSV), or grayscale).
- Color-based segmentation to distinguish foreground characters from background noise.
- Thresholding and binary image generation.
- Noise suppression and [morphological operations](https://en.wikipedia.org/wiki/Mathematical_morphology).

<div style="text-align: center; padding-top: 10px;">
    <div style="display: flex; align-items: center; justify-content: center; gap: 20px; flex-wrap: wrap;">
        <img src="images/0001.webp" alt="Earlier image variation"
             style="width: 40%; max-width: 180px; height: auto;">
        <span style="font-size: 28px;">&#8594;</span>
        <img src="assets/1/0001.png" alt="Later image variation"
             style="width: 40%; max-width: 180px; height: auto;">
    </div>
    <p style="margin-top: 16px;">
        <em>Figure 3: <code>0001.webp</code> (noisy red characters) → <code>0001.png</code> (clean binary: white characters on black).</em><br>
    </p>
</div>

### 2. Character Region Detection

Since the characters follow a fixed two-row arrangement, their approximate locations can be investigated using:

- Image cropping and region-of-interest (**ROI**) extraction.
- Horizontal and vertical projections.
- [Connected component analysis](https://en.wikipedia.org/wiki/Connected-component_labeling).
- Contour detection ([OpenCV docs](https://docs.opencv.org/4.x/d4/d73/tutorial_py_contours_begin.html)).
- Morphological filtering.

The objective is to **isolate the six character regions** while suppressing the randomly distributed Digikala smile symbols.

<div style="text-align: center; padding-top: 10px;">
    <div style="display: flex; align-items: center; justify-content: center; gap: 20px; flex-wrap: wrap;">
        <img src="assets/2/0001_grid.png" alt="Fixed 2x3 ROI grid"
             style="width: 28%; max-width: 180px; height: auto;">
        <span style="font-size: 28px;">&#8594;</span>
        <img src="assets/2/0001_roi.png" alt="Cleaned image with ROI boxes"
             style="width: 28%; max-width: 180px; height: auto;">
        <span style="font-size: 28px;">&#8594;</span>
        <div style="display: flex; align-items: center; width: 40%; max-width: 360px;">
            <img src="assets/2/0001_roi_0.png" alt="ROI 0" style="width: 12%; height: auto; display: block;">
            <img src="assets/2/0001_roi_1.png" alt="ROI 1" style="width: 12%; height: auto; display: block;">
            <img src="assets/2/0001_roi_2.png" alt="ROI 2" style="width: 12%; height: auto; display: block;">
            <img src="assets/2/0001_roi_3.png" alt="ROI 3" style="width: 12%; height: auto; display: block;">
            <img src="assets/2/0001_roi_4.png" alt="ROI 4" style="width: 12%; height: auto; display: block;">
            <img src="assets/2/0001_roi_5.png" alt="ROI 5" style="width: 12%; height: auto; display: block;">
        </div>
    </div>
    <p style="margin-top: 16px;">
        <em>Figure 5: Character region detection via fixed 2&times;3 ROI grid.</em><br>
    </p>
</div>

### 3. Character Recognition

After isolating the character regions, several recognition approaches can be explored:

- [Template matching](https://en.wikipedia.org/wiki/Template_matching).
- Feature extraction and traditional machine learning classifiers.
- [Optical Character Recognition (OCR)](https://en.wikipedia.org/wiki/Optical_character_recognition).
- [Convolutional Neural Networks (CNNs)](https://en.wikipedia.org/wiki/Convolutional_neural_network).

A particularly interesting aspect is the **limited character vocabulary** and the **fixed code structure**, which can simplify the recognition problem.

### 4. Code Reconstruction and Validation

The extracted characters must be reconstructed in the correct reading order:

```text
Upper row: DKX
Lower row: YZ1

Reconstructed code: DKXYZ1
```

The resulting string must contain **exactly six characters** and satisfy the validity condition.

### Suggested Tools

| Library | Potential Application |
| --- | --- |
| [NumPy](https://numpy.org) | Array manipulation and numerical operations |
| [OpenCV](https://opencv.org) | Image preprocessing, segmentation, and morphology |
| [Pillow](https://python-pillow.org) | Image loading and manipulation |
| [Matplotlib](https://matplotlib.org) | Image visualization |
| [scikit-image](https://scikit-image.org) | Image processing and feature extraction |
| [scikit-learn](https://scikit-learn.org) | Traditional machine learning classifiers |
| [PyTorch](https://pytorch.org) | CNN-based character recognition |

These are **suggested tools** rather than mandatory dependencies. The dataset itself does not prescribe a particular approach.

## ⚙️ Dataset Collection & Security Observations

One particularly interesting aspect of this competition was the accessibility of the image delivery mechanism.

During my investigation, I observed several characteristics that substantially reduced the effort required to collect the challenge images:

1. **Unauthenticated access:** The image-fetching API endpoints did **not** require an authenticated user session.
2. **No apparent rate limiting:** The endpoints used for retrieving these images did not appear to enforce effective [request-rate restrictions](https://en.wikipedia.org/wiki/Rate_limiting) during my observations.
3. **Consistent image properties:** The challenge images followed a predictable resolution of **480 × 480 pixels** and used the **WebP** format, making them distinguishable from other product images.
4. **Predictable image positions:** The special images appeared exclusively in the **second, third, or fourth** positions among a product's images.

These observations made it possible to narrow down the search space considerably.

### Security Perspective

This situation illustrates how seemingly minor implementation decisions can affect the security of a competition mechanism.

In particular, relying on publicly accessible image endpoints without appropriate request controls can make automated collection considerably easier than intended.

The combination of **predictable image properties** and **restricted image positions** further reduced the search space.

This is a useful case study in considering:

- API access control.
- Rate limiting and abuse prevention.
- Predictable resource identification.
- Information exposure through publicly accessible endpoints.
- The limitations of visual challenges when their underlying resources are easily enumerable.

> **A visual challenge should not be considered secure merely because its contents are difficult for humans or automated systems to interpret.**

## ⚠️ Disclaimer & Research Intent

This repository is published for **educational, analytical, and research purposes**.

My involvement in this investigation was limited to examining the weaknesses of the visual challenge mechanism and understanding how its implementation could be analyzed from a security and computer vision perspective.

> **I did not develop or use a tool to gain an unfair advantage during the competition or obtain prizes through automated code extraction.**

The observations and collected images were shared approximately **one month after the competition had ended**.

This repository is **not** intended to facilitate unauthorized access, interfere with ongoing competitions, or exploit any active promotional mechanism.

The collection and analysis described here should be understood in the context of a **completed event** and as an example of examining the security properties of a publicly accessible system.

## 📚 Further Reading & References

- [OpenCV Documentation](https://docs.opencv.org) - image preprocessing, segmentation, morphology, and contours.
- [scikit-image User Guide](https://scikit-image.org/docs/stable/user_guide.html) - image processing and feature extraction.
- [PyTorch Tutorials](https://pytorch.org/tutorials/) - building CNN-based character recognition models.
- [WebP Compression Study](https://developers.google.com/speed/webp) - the image format used by the dataset.
- [OWASP API Security Top 10](https://owasp.org/API-Security/) - API access control and abuse-prevention considerations.
- [Regular Expressions (Wikipedia)](https://en.wikipedia.org/wiki/Regular_expression) - background for the validation rule.
- [CAPTCHA (Wikipedia)](https://en.wikipedia.org/wiki/CAPTCHA) - context on visual challenge mechanisms.

## 📜 License

The original **code and documentation** in this repository are licensed under the [MIT License](LICENSE).

The **dataset images** were collected from Digikala's Black Friday Treasure Hunt. Their original copyright and other applicable rights remain with their respective owners.

## 👤 Author

<table>
  <tr>
    <td align="center" width="180">
      <b>Amirhossein Heydari</b><br>
      <sub>Project Author &amp; Maintainer</sub>
    </td>
    <td>
      <b>🔗 GitHub:</b> <a href="https://github.com/mr-pylin">@mr-pylin</a><br>
      <b>📦 Project:</b> Digikala Treasure Hunt<br>
      <b>💬 Contact:</b> Open an <a href="https://github.com/mr-pylin">issue</a> or reach out via GitHub for questions and discussions.
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://github.com/mr-pylin">
    <img src="https://img.shields.io/badge/GitHub-mr--pylin-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub">
  </a>
</p>

---

<p align="center">
  <sub>Built for experimentation, computer vision research, and curiosity. 🔍</sub>
</p>
