# Project rules

The project takes place during several weeks. The overall goal of the project is to experiment with image segmentation using various techniques, from very simplistic ones to complex. Students work on the project in groups of ideally 2 people (1 is also allowed, and 3 in extraordinary cases).

Each group chooses a different dataset where a pixel-level dense semantic segmentation task can be defined.

## Project activities

- **Decide on a dataset that provides pixel-level dense segmentation masks and download it or part of it.**
  - Ideas: <https://www.kaggle.com/datasets?tags=16717-Image+Segmentation> but you can also use others.
  - Ideally 100 MB to 10 GB, start small. Consider using only a subset of images if the dataset is very large. Images should be at least 100x100 pixels, but more is also possible
  - If a dataset has more than 2 classes, start by grouping classes to reduce yourself to a 2-class classification problem
  - If images are very large, e.g. more than 1MPixels each, you can consider cropping them or resizing them (and the masks!) to be smaller, for ease of work
  - You can also build a custom dataset (need probably ~200 images, depending on the object)
- **Make a picture where you visualize some images and the corresponding segmentation masks, which should have the same size of the images**  E.g. make a picture with 10 rows; in each row, we have the image on the left and the corresponding segmentation mask on the right.
- **Decide on a meaningful split between training/validation/testing data.** You can use the split proposed by the dataset if there is one.
- **Part 1: experiment with segmentation-by-classification approaches.** The goal is to build a classifier that takes as input the features computed for a given pixel of a given image, and produces as output the class of that pixel. If you have two classes in your segmentation mask (as you should at the beginning), this means training a binary classifier. Note that even a given image with a ground truth segmentation mask, you can extract a large amount of samples, up to one per pixel!  Once you have a trained classifier, you can apply this classifier to segment a test image by applying it to every single pixel of the test image and assembing the results.
  - **1.1:** start with a very simple classifier (e.g. a logistic regression) that uses as inputs the RGB values for a single pixel (3 values) and produces as output the probability that the pixel is class 1 or 0. Depending on your specific task, the classifier might work decently or terribly. If your images are grayscale, you can use a single value (its intensity).
    - Given a training set of images, build a training set for your classifier extracting a fixed number of random pixels from each image; e.g. if you have 100 training images and you extract 50 pixels at random from it, you will have 5000 training samples for your classifier. Each sample is composed by the pixel's RGB values and the corresponding class extracted from the mask at the same coordinates.
    - Similarly, build a test set from your testing images
    - Train a very simple classifier (e.g. logistic regressor or knn)
    - Evaluate the classifier on the test data, compute AUC, Accuracy, confusion matrix.
    - Whatever the performance, try applying the classifier on a testing image, which implies classifying each of its pixels. Visualize the resulting mask for a few images of the testing set.
  - **1.2:** Instead of using as input to your classifier only the RGB values of the individual pixel, consider a small image patch (e.g. 15x15 pixels) centered on the pixel itself. The output is still the probability of class 1 of the central pixel of the patch. Try using the raw RGB values of the patch (flattened to a 1D vector) as features, as seen in the image classification notebook. Also try computing simple features, such as the average RGB values within the patch, the variance of the pixel within the patch, the average magnitude of the gradient within the patch, etc.  Also try using other classifiers (e.g. random forest, SVM, MLP)
  - **1.3:** use as patch classifier a simple MLP (operating on a flattened view of the patch: e.g. a 15x15 RGB patch flattens to a 1D array with 15\*15\*3 elements) or a CNN (operating on a 3D array with the dimension of the patch, such as 15x15x3).
- **Part 2: using Fully Convolutional Networks and U-Nets as patch classifiers (upcoming).**

## Schedule

| Date | Activities |
|---|---|
| **Wed 11.11** | dataset choice, group formation, dataset choice, ingestion and visualization, work on steps 1.1 and 1.2. |
| **Wed 18.11** | work on step 1.3 |
| **Wed 25.11** | intermediate presentations (not graded), start work on Part 2 |
| **Wed 2.12** | work on Part 2, preparation for final presentations |
| **Wed 9.12** | final presentations and oral discussion of the project (graded) |

## Evaluation criteria

NOT the absolute performance you obtain. Instead: the quality of the work, visualizations, presentation, understanding of the solution and its implementation.

---

## Submission and assessment

- The goal of the project is **not** to achieve the best possible result, but to thoroughly understand the methods used and the results obtained, and to present them clearly.
- The project is assessed during an **oral presentation** (supported by slides), followed by a few questions that may go into the details of the code developed for the project.
- The **slides (PDF)** and the **complete code (ZIP or ipynb)** must be submitted to the dedicated activity on iCorsi **before** the presentation.
- A separate report is not required, but the notebook must be documented (with markdown cells), at least in broad terms. The datasets used must **not** be included in the submission, but the notebook must document where to download them and where to put them.
- **Maximum presentation length:**

  | Group size | Max length |
  |---|---|
  | 1 person | 5 minutes |
  | 2 people | 6 minutes |
  | 3 people | 7 minutes |

- **Assessment criteria:**
  - Quality and clarity of the presentation (delivery, slides and illustrations, keeping to time)
  - Technical quality of the work, appropriateness of the methods, depth of analysis
  - Thorough understanding of the methods and of the code developed

## Notes on the use of LLMs

- Using LLMs to support development is acceptable, but students must thoroughly understand **every single element shown in the slides** (without exception) and **every line of submitted code** (with a few exceptions listed below).
- If asked, students must be able to explain and justify every element shown in the slides, including text, graphics, images and videos. Otherwise, the whole project will be graded as seriously insufficient and, depending on how serious the problem is, so will the whole course.
- During the presentation, students must **keep their code open** so they can refer to it if asked. Students must be able to explain any part of the code, for example the meaning and content of a variable or what a called method does.
- It is acceptable for a few limited features to be implemented in a way that the student does not fully understand, especially advanced or secondary aspects that are not central to the project's main results but are interesting to present to the class. If some limited parts of the code are written by an LLM (or taken from online sources) and not fully understood by the student, the student is responsible for doing **both** of the following:
  - Wrap that code in dedicated, self-contained functions and label them accordingly (comment: `#Generated by LLM`). Students must still be able to explain the interface of these functions (inputs/outputs), but not how they work internally.
  - State, on the slides that use this code, which features were implemented this way.
- **Tips:**
  - Keep the slide structure simple, and do not use LLMs to generate the presentation or its text (which should be very short and simple, with the focus on content).
  - Using LLMs for debugging is a good idea once you have tried to interpret the error message yourself, as long as you fully understand the cause of the bug and the fix.
  - Run LLM-generated code (and your own!) line by line in the notebook, checking that the variables contain what you expect.
  - Using agents that operate on the code, however simple, is strongly discouraged.
