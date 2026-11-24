# Dataset: Flickr8k

The data is **not** committed to this repository.

Expected layout:

```
C3_Image_Captioning/data/flickr8k/Flicker8k_Dataset/*.jpg   (8,091 images)
C3_Image_Captioning/data/flickr8k/Flickr8k.token.txt         (5 captions per image)
```

Either download from Kaggle (`kaggle datasets download -d adityajn105/flickr8k`; then convert `captions.txt` to the token format or point the loader at it) or from the GitHub release mirror used for this run:

```bash
curl -LO https://github.com/jbrownlee/Datasets/releases/download/Flickr8k/Flickr8k_Dataset.zip
curl -LO https://github.com/jbrownlee/Datasets/releases/download/Flickr8k/Flickr8k_text.zip
```

ImageNet weights for InceptionV3 and VGG16 (Keras, from `fchollet/deep-learning-models` GitHub releases) are downloaded automatically into `data/cache/`, where the extracted CNN features are also cached.
