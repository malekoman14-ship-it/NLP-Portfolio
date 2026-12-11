# Module 07 — Sentiment and Emotion Analysis

**Oman Malek · ITAI 2373 · Natural Language Processing**

In Lab 07, I explored how the words people use and the way they speak can convey emotion. I compared sentiment tools on written examples, trained classifiers using TF-IDF features, and tested whether combining text with simulated audio improved emotion classification.

[View the notebook and saved results](./L07_Malek_Oman_ITAI2373.ipynb) · [Open in Google Colab](https://colab.research.google.com/github/malekoman14-ship-it/NLP-Portfolio/blob/main/Module%2007%20Sentiment%20and%20Emotion%20Analysis/L07_Malek_Oman_ITAI2373.ipynb)

## When sentiment depends on context

I tested VADER and TextBlob on informal messages, sarcasm, and mixed opinions. Both tools labeled “Arre wah, you finally replied after three days!” as neutral. A reader familiar with the Hindi expression and the delay might hear a teasing tone. This example showed me how much meaning can depend on shared context.

## Comparing text and audio

I used librosa to extract features such as pitch and energy from simulated audio. For the final experiment, I paired 20 text examples with audio representing four emotions — happy, sad, angry, and neutral.

| Model input | Features | Test accuracy |
| --- | ---: | ---: |
| Text only | 50 | 16.7% |
| Audio only | 6 | 83.3% |
| Text and audio combined | 56 | 83.3% |

## What I learned

Adding text features matched the audio-only score in this experiment. The dataset was small, and the simulated audio used patterns designed to represent each emotion. I would repeat the comparison with recordings from different speakers, especially examples where the words sound positive but the speaker’s tone suggests frustration.
