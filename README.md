<p><a href="https://anastasiou.dev">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/hero-narrow.webp">
    <img src="assets/hero.webp" width="100%" alt="Anastasis Anastasiou. A 17th-century watercolor of a red and white tulip, annotated like a botanical plate. Petals, what people touch: React, Three.js, TypeScript. Stem, what carries it up: Python, FastAPI. Leaves, what turns light into sugar: Whisper, scikit-learn, MediaPipe. Roots, what it all stands on: C.">
  </picture>
</a></p>

I'm a first-year Computer Science student at the National and Kapodistrian University of Athens. I like knowing how a thing works all the way down, so I write C, train models, and build the interface people end up using. Then I measure whether any of it helped.

In my first autumn here I entered five hackathons and a programming contest, and my teams came first in two of the hackathons.

[Website](https://anastasiou.dev) &nbsp; [CV](https://anastasiou.dev/cv) &nbsp; [LinkedIn](https://www.linkedin.com/in/anastasis-anastasiou-049084246) &nbsp; [Email](mailto:anastasis@anastasiou.dev)

<p><img src="assets/root-1.svg" width="100%" alt=""></p>

## StudentBridge

**1st place of 24 teams, EKPATHON 2026**

A Deaf student in a Greek lecture hall usually has no interpreter. [StudentBridge](https://github.com/Anasteiro/StudentBridge) takes a recorded lecture and gives it back as Greek Sign Language, adapted notes, and hands-free control, on the student's own laptop.

I built SignFlow, the part that signs. It transcribes the lecture, puts the words in Greek Sign Language order, and a 3D avatar performs them. Sign language is not Greek with hands. It has its own word order:

<p><picture>
  <source media="(max-width: 600px)" srcset="assets/sentence-narrow.webp">
  <img src="assets/sentence.webp" width="100%" alt="Word alignment for “I did not understand recursion.” The Greek is Δεν κατάλαβα την αναδρομή. In Greek Sign Language order it becomes ΚΑΤΑΛΑΒΑΙΝΩ (understand), ΟΧΙ (not), then ΑΝΑΔΡΟΜΗ (recursion), which has no sign and is spelled letter by letter. The article την is dropped.">
</picture></p>

<sub>**Fig. 1.** Real output of the grammar module. “Not” moves after the verb and the article disappears. No Deaf signer has reviewed the signing yet, which is the most important open problem in the project.</sub>

Python, FastAPI, Three.js, Whisper, MediaPipe. Made with Konstantinos Samarinas, Christos Milaios and Sofia Dimitriou. [Read the case study](https://anastasiou.dev/projects/studentbridge).

<p><img src="assets/root-2.svg" width="100%" alt=""></p>

## Lookalike Finder

**Archimedes Open-Innovation Hackathon, November 2026**

Given 300 known clients, [Lookalike Finder](https://github.com/Anasteiro/dinnovation-lookalike-finder) ranks 24,424 Greek food businesses by how much they resemble them, and explains each result in plain Greek. The client list was confidential, so everything runs offline.

The obvious upgrade was a neural embedding model. We tried two, and the older, simpler method won:

<p><picture>
  <source media="(max-width: 600px)" srcset="assets/recall-narrow.webp">
  <img src="assets/recall.webp" width="100%" alt="Share of hidden clients found in the top 2,000, with 95% intervals. TF-IDF and SVD, the method we kept: 55.2% ± 1.6. multilingual-e5-base: 50.3% ± 2.3. BGE-M3: 48.8% ± 2.6. Same activity code, the baseline: 7.5% ± 1.2. Chance is 8.2%.">
</picture></p>

<sub>**Fig. 2.** We hid 20% of the clients and counted how many came back. Mean and 95% interval over ten random splits. When we hid a whole region or sector instead, recall fell to chance: it finds more of what it has seen, not new territory.</sub>

Python, scikit-learn, FastAPI, React, TypeScript. We did not place. I wrote up what the winning number does not say: [TF-IDF beat two neural models on our data](https://anastasiou.dev/notes/tf-idf-beat-two-neural-models).

<p><img src="assets/root-3.svg" width="100%" alt=""></p>

## Smaller plantings

**[Quality Reports](https://github.com/konsamarinas/ekpathon-mini-2026-1)**, in C. Passengers rate the state of their bus from a terminal app for Athens public transport. Four of us, three hours, no AI tools allowed. 1st of 10 teams at Ekpathon Mini 2026.

**[Enodia](https://github.com/CtrlTheCityGov/Enodia)**, in Python and JavaScript. An open map of Athens built on the city's own data, with step-free walking routes. A two-developer project at the Apps4Athens hackathon. I worked on the map: 3D buildings, layers, and the routing drawer.

**[Polychronis](https://github.com/kostaspl/polychronis-commit-ath)**, in TypeScript. A deadpan voice concierge who plans your baptism, your wedding, and your send-off. Built in one day for a comedy hackathon. I worked on the front end. It did not win, but the demo worked.

## Growing now

- **StudentBridge**: preparing it for the Archimedes business accelerator, and working toward putting it in front of Deaf signers.
- **Algorithms**: regular practice after my first GRCPC, aiming for an NKUA team at the ICPC regionals.
- **Research**: I want to join a university lab early, in systems, machine learning, or theory, and stay long enough to contribute.

## Field log

<!-- RECENT:START -->
- `2026-12-03` [StudentBridge](https://github.com/Anasteiro/StudentBridge): Redesign the frontend and add an English/Greek interface switch
- `2026-11-30` Released **FacePilot v1.0** in [StudentBridge](https://github.com/Anasteiro/StudentBridge/releases/tag/facepilot-v1.0)
- `2026-11-08` [dinnovation-lookalike-finder](https://github.com/Anasteiro/dinnovation-lookalike-finder): Release v30.6: faster market build, PU features and analysis (results unchanged)
- `2026-10-10` [anasteiro.github.io](https://github.com/Anasteiro/anasteiro.github.io): Update README.md
<!-- RECENT:END -->

<br>

<sub>The tulip is [*Study of a Tulip (Anvaers)*](https://clevelandart.org/art/2020.131) by Pieter Holsteyn II, c. 1645, from the Cleveland Museum of Art (CC0). The roots and annotations are mine, [drawn in code](design/plates.html).</sub>
