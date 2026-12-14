---
title_en: Archetypes and the Zeitgeist in the Age of Generative AI
title_ko: AI 시대의 원형과 시대정신
dek_en: A study of archetypes and feedback loops inside generative AI, and the direction they point.
dek_ko: 생성형 AI에서 원형이 어떤 모습으로 드러나는지, 사람과 AI가 서로 어떤 영향을 주고받는지 살피고 앞으로 무엇이 필요한지 생각해 본다.
cover_en: Stories written with the same AI ideas grow more alike
cover_ko: 같은 AI 아이디어로 시작한 이야기들은 서로 닮아 간다
tag_en: Research
tag_ko: 연구
section: 연구
kind: article
topic: 철학
category_ko: 철학
category_en: Philosophy
category: think
order: 2
summary_en: This report examines how theories of archetypes and of the Zeitgeist work in the age of generative artificial intelligence (AI) and where they are heading. The old question is why people who never met come to think alike, and the study asks how it recurs inside AI. The study first surveys the state of generative AI in 2025 and 2026 and the recent disputes, which show why the question matters now. The method is a review of experiments, field data and the sociology of science. Archetype-like patterns do appear, and they divide conceptually into two layers. One layer comes from human tendencies that favor certain kinds of stories, and models repeat it. The other comes from the skew of training data and from design choices, and only looks universal. A feedback loop spreads both layers. People use the same tools, their output grows alike, and that output becomes the next round of data. The loop can already be measured in writing and speech. Without change it is likely to deepen the average and thin out the edges, first for languages and cultures with a small share of the data. Wider model choice, protected human-made material and regular measurement of diversity push the other way.
summary_ko: 생성형 AI의 결과물이 서로 닮아 가는 데는 사람이 오래전부터 특정한 이야기에 끌려 온 성향과 학습 자료의 치우침이 함께 작용한다. 여기에 사람들이 같은 도구를 쓰면서 그 결과물이 다음 학습 자료가 되면 닮음은 더 커진다. 그래서 원형처럼 보이는 패턴 가운데 정말 사람에게서 온 것과 겉으로만 보편적인 것을 가려야 한다.\n이대로 두면 결과물은 평균으로 몰리고 소수 언어와 문화가 먼저 영향을 받는다. 글은 모델 선택지를 넓히고, 사람이 만든 자료를 지키고, 다양성을 꾸준히 재자고 제안한다. AI 창작물이 왜 비슷해 보이는지 궁금했던 독자라면 그 까닭을 여기서 찾을 수 있다.
author: @yhk
tags: 원형 / archetype / 元型 / archétype / 집단무의식 / collective unconscious / 集合的無意識 / inconscient collectif / 시대정신 / Zeitgeist / 時代精神 / esprit du temps / 동시 발견 / multiple discovery / 同時発見 / découverte simultanée / 생성형 AI / generative AI / 生成AI / IA générative / 문화적 끌개 / cultural attractor / 文化的アトラクター / attracteur culturel / 동질화 / homogenization / 均質化 / homogénéisation / 되먹임 / feedback loop / フィードバック / boucle de rétroaction / 축의 시대 / Axial Age / 枢軸時代 / âge axial / 융 / Jung / ユング / Jung / 머튼 / Merton / マートン / Merton / 확산 모델 / diffusion model / 拡散モデル / modèle de diffusion
image: img/02-two-statuettes.jpg
image_alt: 3세기 키프로스의 테라코타 여인상 두 점
image_credit_en: Two terracotta statuettes of a woman, Cypriot, 3rd century BCE. The Metropolitan Museum of Art, 74.51.1728 and 74.51.1732, The Cesnola Collection. CC0 public domain. Source: metmuseum.org/art/collection/search/241283, metmuseum.org/art/collection/search/241287. Duotone by .webwobble.
image_credit_ko: 여인상 두 점, 키프로스, 기원전 3세기, 테라코타. 메트로폴리탄미술관 74.51.1728, 74.51.1732, The Cesnola Collection. 퍼블릭 도메인(CC0). 출처: metmuseum.org/art/collection/search/241283, metmuseum.org/art/collection/search/241287. 듀오톤 처리 .webwobble.
date: 2026-10-04
---
=== en
<p class="kw"><span>Keywords</span> archetype, Zeitgeist, cultural attractor, feedback loop, homogenization, multiple discovery, generative AI</p>

## Ⅰ. Introduction

> [Question] In an age when the same question brings back similar answers, in what form does the old puzzle of why people who never met come to resemble each other return?

### 1. Problem statement

Societies with no contact produce similar myths and symbols. Generative artificial intelligence (AI), which makes new text, pictures and sound, has made the puzzle practical again, so it is worth putting first. People in distant places have similar thoughts in the same period. If nothing connected them, why the resemblance? Jung answered that a frame is laid down in the human mind beforehand. He called the sketches it draws of figures and stories, such as the mother or the hero, archetypes, and he called the layer of mind that all people were said to inherit the collective unconscious.[^1] Hegel answered that a spirit runs through each age. The idea later came to be called the Zeitgeist, and it means that people of one age, however differently they seem to think, move within the same current.[^2]

The spread of generative AI has made the questions practical again. Ask a chatbot the same thing and many people get similar answers. Type "cat" into an image generator and similar cats come out. Several companies release similar models in the same months. People say that AI brings out the collective unconscious. People also say that AI makes everyone think alike. Both claims need checking against evidence.

There is a reason to ask now. Generative AI became a mainstream tool within a few years (Ⅱ-1), the mix of published content has already shifted (Ⅱ-2), Korea and the EU have begun to enforce marking rules (Ⅱ-3), and disputes over training data, model collapse and mass-produced low-quality output are under way (Ⅱ-4 to Ⅱ-6).

### 2. Questions of this report

The central question is how archetype-like patterns and a shared sense of the times are made in the age of generative AI, and where they are heading. It has four parts.

1. What is it, concretely, that looks like an archetype inside generative AI?
2. By what route is a shared sense of the times made when AI is in daily use?
3. Can the arrival of generative AI itself be read as multiple discovery, the old pattern of similar things appearing at the same time?
4. As AI spreads further, which way will these forces push, and on what evidence?

### 3. Method and scope

This is a literature review. Theories come from primary works or standard records. AI evidence is limited to papers in journals and conference proceedings, with preprints posted to the open repository arXiv marked as such. No new experiment was run, and every number is a value reported in the original paper. Chapter Ⅱ gathers 2025–2026 figures from surveys, company statements as relayed by the press, court records and official guidelines, and says which is which. Technical terms are explained where they first appear.

<aside class="term"><b>Homogenization and feedback loop</b> Homogenization is the process by which the output of different people or models grows alike. A feedback loop is a cycle in which a result returns as a cause and strengthens the same direction. Here it often means AI output becoming the training data of later AI.</aside>

Some passages state the author's own judgment. They are marked "the author's view" and are kept apart from findings. Section Ⅷ lists the limits of the evidence. One of them is that few studies measured Korean directly.

## Ⅱ. Current state and recent issues

> [Question] How widely is generative AI already used, how much of what appears in the world does it produce, and how are law and platforms responding?

The question posed in the introduction carries weight only once the scale of the present is known. This chapter checks, in turn, use, content, rules, lawsuits and research disputes in 2025–2026.

### 1. Eight hundred million weekly users

Generative AI became an everyday tool within a few years. OpenAI's chief executive said at its developer event in October 2025 that ChatGPT, its conversational AI service, had reached 800 million weekly users. It is a company figure and has not been verified outside.[^3]

Survey figures are lower and more careful. In a Pew Research Center survey of February to March 2025 (5,123 adults), 34% of US adults had used ChatGPT, and 58% of those aged 18 to 29. In February 2026 the figure was 44%. The 2026 survey also asked about other chatbots, so its wording differs from the earlier one.[^4] In Korea, the Ministry of Science and ICT's 2025 Internet Usage Survey (released March 31, 2026; 22,671 households, 50,750 people) found that 44.5% had used generative AI, up 11.2 points from 33.3% the year before. Paid subscribers were 7.9%. Among services used, ChatGPT was named by 41.8% and Gemini by 9.8% (Figure 1).[^5]

<figure class="chart" id="fig1">
<figcaption><b>Figure 1</b> Share of adults who have used generative AI (%)</figcaption>
<div class="bars" role="img" aria-label="Korea 2024 33.3, Korea 2025 44.5, US 2025 34, US 2026 44">
<div class="br"><span class="bl">Korea 2024</span><span class="bt"><i style="width:66.6%" title="33.3%"></i></span><b>33.3</b></div>
<div class="br hi"><span class="bl">Korea 2025</span><span class="bt"><i style="width:89%" title="44.5%"></i></span><b>44.5</b></div>
<div class="br"><span class="bl">US 2025</span><span class="bt"><i style="width:68%" title="34%"></i></span><b>34</b></div>
<div class="br"><span class="bl">US 2026</span><span class="bt"><i style="width:88%" title="44%"></i></span><b>44</b></div>
</div>
<p class="src">Source: Ministry of Science and ICT, 2025 Internet Usage Survey (Mar. 31, 2026); Pew Research Center (June 2025, 2026). Korea asks about generative AI in general, the US about ChatGPT in 2025 and chatbots in 2026, so the bars are not on one scale. Bars end at 50%.[^4][^5]</p>
</figure>

### 2. Ninety thousand songs a day

When more people use the tools, the mix of what gets published changes. The streaming service Deezer has reported the share of AI-made tracks among its daily uploads. It was 10% in January 2025, when it introduced a detection tool, 28% in September 2025 and 44% in April 2026. In July 2026 about 90,000 tracks a day made up more than half of all uploads (Figure 2). The company said these tracks drew only 1 to 3% of all plays, and that it demonetized the 85% of AI tracks it judged fraudulent. All of these are company statements relayed by the press.[^6]

<figure class="chart" id="fig2">
<figcaption><b>Figure 2</b> Share of AI-generated tracks among Deezer's daily uploads (%)</figcaption>
<div class="bars" role="img" aria-label="January 2025 10, September 2025 28, April 2026 44, July 2026 over 50">
<div class="br"><span class="bl">Jan 2025</span><span class="bt"><i style="width:20%" title="10%"></i></span><b>10</b></div>
<div class="br"><span class="bl">Sep 2025</span><span class="bt"><i style="width:56%" title="28%"></i></span><b>28</b></div>
<div class="br"><span class="bl">Apr 2026</span><span class="bt"><i style="width:88%" title="44%"></i></span><b>44</b></div>
<div class="br hi"><span class="bl">Jul 2026</span><span class="bt"><i style="width:100%" title="over 50%"></i></span><b>&gt;50</b></div>
</div>
<p class="src">Source: Deezer statements as reported by Engadget (Apr. 2026) and DJ Mag. The September 2025 value was reported as fully AI-generated tracks, and definitions may differ between dates. Bars end at 50%.[^6]</p>
</figure>

Web text points the same way. The web-analytics firm Graphite estimated the share of newly published English articles judged AI-written, using Common Crawl, a public archive of web pages. It passed half around November 2024, and a follow-up covering data to March 2026 found it hovering around half since early 2025. The same analysis found that 86% of articles shown in Google Search were written by people. Detector accuracy is disputed, so the values should be read as estimates. Estimates for academic papers appear in Ⅴ-2.[^7]

A word has appeared for this. The Merriam-Webster dictionary chose slop as its 2025 word of the year, and defines it as low-quality digital content produced in quantity with AI.[^8]

### 3. The year the Framework Act on Artificial Intelligence took effect

Korea put its Framework Act on the Development of Artificial Intelligence and Establishment of Trust (hereafter the AI Basic Act) into force on January 22, 2026. Output of generative AI must be marked as AI-made, and deepfakes, meaning realistic fake video and voice made with AI, must carry a mark people can recognize when they are hard to tell from reality. Fines go up to 30 million won, and there is a grace period of at least one year in which violations are pointed out and no fine is imposed.[^9] Article 50 of the EU AI Act carries transparency duties including marking of generated content, and law-firm commentary reports that it applies from August 2, 2026. A draft code of practice for implementing it was published in January 2026. Platforms moved earlier.[^10] Spotify said on September 25, 2025 that it had removed more than 75 million spam tracks over the previous 12 months, and announced a spam filter, limits on unauthorized voice imitation and support for a disclosure standard for AI use from DDEX, the music industry's digital data exchange body.[^11]

<p class="tcap" id="tab1"><b>Table 1</b> Legal and platform responses to AI-generated material</p>

| Actor | Date | Content |
|---|---|---|
| Korea's Framework Act on the Development of AI and Establishment of Trust[^9] | In force Jan. 22, 2026 | Duty to mark output, human-recognizable marks for deepfakes, fines up to 30 million won, grace period of one year or more |
| EU AI Act, Article 50[^10] | Applies Aug. 2, 2026 | Marking of generated content and transparency duties, draft code of practice published |
| Spotify[^11] | Announced Sept. 25, 2025 | More than 75 million spam tracks removed, spam filter, limits on voice imitation, support for an AI disclosure standard |

### 4. The $1.5 billion settlement

The source of training material is also a question in court. In the US, in the Bartz case brought by authors against Anthropic, the judge ruled in June 2025 that training itself counted as fair use, an exception that allows use without the owner's permission, but that obtaining the books from pirate sites was unlawful. On September 25, 2025 the judge gave preliminary approval to a $1.5 billion settlement, about $3,000 per book.[^12] The UK High Court ruled on November 4, 2025 in Getty Images v Stability AI, largely for Stability AI, a maker of image-generating AI. A model does not store copyright works, it held, so it is not an infringing copy under the law, and only a narrow trademark claim succeeded. Getty dropped its claim about training itself during the trial.[^13]

In Korea, the three terrestrial broadcasters (KBS, MBC and SBS) sued Naver in January 2025, claiming that it used their news articles without permission to train HyperCLOVA, Naver's family of AI models, and asking for damages and a ban on that training. Naver answered that news reporting is not protected under the copyright act. The broadcasters argued that their supply contracts assumed portal display and did not cover AI training. A second hearing took place in November 2025. As of the latest press reports, the case was still in its hearings.[^14][^15]

The three cases come from different countries and turn on different issues. They share one feature. What was used for training became the legal question. It is the same problem as the skew layer discussed later, the layer that arises because training data lean toward those who write most online (Ⅳ-4).

<aside class="term"><b>Skew layer</b> The part of what AI repeats that comes from training data and design choices, separate from tendencies of the human mind. It follows the people who write most online and so does not hold for everyone. Section Ⅳ-4 treats it in detail.</aside>

### 5. Do models really collapse?

Model collapse is the process in which AI trained again and again on AI output keeps what is ordinary and forgets what used to appear rarely. Shumailov and colleagues reported in 2024 that when models are trained repeatedly on the output of earlier models, the tails of the original distribution, the rare cases, disappear.[^16] Gerstgrasser and colleagues changed the condition the same year. When synthetic data made by AI replace the real data written by people, training heads toward collapse, but when synthetic data accumulate alongside real data, collapse is avoided. The two studies used different settings, so the question moved from whether collapse happens to how the data are composed.[^17]

### 6. Pictures that became elevator music

The same pattern has been measured in images. Hintze and colleagues reported in Patterns in December 2025 an automated loop in which the image-description model LLaVA described a picture drawn by the image generator Stable Diffusion XL and the description was drawn again. Across 700 runs the pictures converged from different starting points on 12 dominant motifs.[^18] The authors called the result visual elevator music. The convergence held when the model pair was changed. Press coverage names a stormy lighthouse and a gothic cathedral among the motifs.

## Ⅲ. Theories

> [Question] What do the theories that try to explain resemblance without contact rest on, and where are they criticized?

The current data show that AI output is already common and that its resemblance is disputed. Reading that resemblance requires first the theories that explained resemblance among people, so this chapter sets out those theories and the criticism of them.

### 1. Why unconnected people look alike

Carl G. Jung held that beneath each person's private unconscious lies a layer shared by all humans, the collective unconscious. Its innate forms are archetypes, such as the mother or the wise old man. Jung said an archetype is an empty form. What is inherited is the capacity to form a picture, and the picture itself is left to experience.[^1]

<figure class="plate" id="pl1">
<img src="img/02-three-figures.jpg" data-pt="50,50,20,46" data-print="photo/issue01/print/02-three-figures_print_gray.jpg" alt="Three standing figures with arms folded or held at the chest: Cycladic marble, Japanese earthenware, Inca silver" loading="lazy">
<figcaption><b>Plate 1</b> Left to right: Cycladic marble female figure (2600–2400 BCE); Dogū earthenware figurine, Japan (undated); Inca silver female figurine (1400–1533).</figcaption>
<p class="src">Collection of The Metropolitan Museum of Art, accession 68.148 / 1978.346 / 1979.206.336. Gifts of Christos G. Bastis, 1968; Mr. and Mrs. Jerome Koizim, 1978; The Michael C. Rockefeller Memorial Collection, Bequest of Nelson A. Rockefeller, 1979. Source: metmuseum.org/art/collection/search/255275, metmuseum.org/art/collection/search/53625, metmuseum.org/art/collection/search/312558. Public domain (CC0, Met Open Access). Print edition converted to grayscale from the original.</p>
</figure>

The ethnologist Adolf Bastian wrote in 1860 that humans share elementary ideas and that local environments dress them differently.[^19] The mythologist Joseph Campbell argued in 1949 that hero myths around the world follow one frame of departure, trial and return.[^20] The structural anthropologist Claude Lévi-Strauss said that the likeness of myths lies in oppositions that the mind uses to organize the world, such as raw and cooked.[^21]

The cognitive science of religion, which explains religion by ordinary brain function and is associated with the cognitive anthropologist Pascal Boyer, drops the hidden layer and points to ordinary brain design. Ideas that break intuition only a little, such as a talking tree, are easy to remember and pass on.[^22] In experiments by Barrett and Nyhof, 48 American college students recalled expectation-violating items from unfamiliar folk tales better than mundane ones.[^23]

Two more accounts need no archetype. People share bodies and environments, so birth and death give everyone the same material. Or there was contact nobody knew about, which is diffusionism. Empirical work on universals fits the first account. Donald Brown compiled traits found in every known society.[^24] Mehr and colleagues found music in every society they examined, with more variation inside societies than between them. Ćwiek and colleagues tested the bouba/kiki effect on speakers of 25 languages from nine families using 10 writing systems, and the pairing of sounds with round and spiky shapes held across them.[^25][^26]

<p class="tcap" id="tab2"><b>Table 2</b> Accounts of similarity without contact</p>

| Account | Main claim | Main objection |
|---|---|---|
| Jung's archetypes[^1] | Innate forms shared by humankind produce symbols | Hard to falsify and hard to tell apart from shared bodies or diffusion |
| Bastian's elementary ideas[^19] | Common elementary ideas take local forms | The list cannot be fixed empirically |
| Campbell's monomyth[^20] | Hero myths share a frame of departure, trial and return | Cases may have been chosen to fit |
| Lévi-Strauss's structuralism[^21] | Myths reflect oppositions the mind uses | The structure may come from the analyst |
| Cognitive science of religion | Slightly counterintuitive ideas are remembered and passed on | Early experiments used narrow samples |
| Shared bodies and diffusion | Common bodies and environments, or unnoticed contact | Each case must be sorted by evidence |

### 2. From the Axial Age to 150 simultaneous inventions

The philosopher Karl Jaspers called the years from about 800 to 200 BCE the Axial Age. Confucius and Laozi in China, the Buddha in India, Socrates in Greece and the prophets in Israel produced similar ethical thought without evident exchange.[^27] Mullins and colleagues tested this against Seshat, a databank of historical records from many societies, across Afro-Eurasia. Traits cited as axial appear in those regions centuries and sometimes millennia earlier, so a single, bounded axial age does not hold.[^28]

The philosopher Hegel wrote in the preface to the *Philosophy of Right* (1820) that philosophy is its own time grasped in thought. The idea that an age has a spirit and that individuals express it is usually named the Zeitgeist. It posits an actor outside individuals, which makes it hard to test.[^2]

Robert Merton gave the question a sociological form.[^29] Ogburn and Thomas compiled in 1922 about 150 cases in which different people made the same invention or discovery independently.[^30] Merton argued in 1961 that in science the common pattern is the multiple, not the single discovery. When the needed knowledge has piled up, discoveries become possible for many people at once.[^29]

### 3. The cultural attractor

The cognitive anthropologist Dan Sperber proposed in 1996 that stories and ideas change a little each time they are passed on, and that the changes drift toward certain shapes. He called those shapes attractors. A shape becomes an attractor when human minds find it easy to remember, tell and believe. Slightly counterintuitive ideas are one example.[^31]

Kirby, Cornish and Smith gave this a laboratory form. In their experiment each participant learned an artificial language from the output of the previous participant. Structure appeared over the generations with no one designing it. The learners' habits shaped the language as it was handed down.[^32]

This report uses the attractor as its working version of the archetype. It keeps what is observed, that similar shapes recur. It drops the claim that a frame is inherited. It matters because passing things along is exactly what generative AI does at scale.

### 4. Morphic resonance

The biologist Rupert Sheldrake proposed in 1981 that natural forms are carried by a field that works across distance.[^33] Nature's editorial that year, by editor John Maddox, titled "A book for burning?", called the book pseudo-science.[^34] The proposal has no mechanism that can be tested, and this report does not treat it as a hypothesis.

## Ⅳ. Archetypes in AI

> [Question] Of the patterns that generative AI keeps returning, which deserve to be called archetypes, and where do they come from?

The theories have divided the causes of resemblance into an inborn frame, a shared body and diffusion. This chapter uses experimental results to ask which of these the resemblance in models comes closest to.

### 1. Models grow alike

Huh, Cheung, Wang and Isola surveyed work showing that the internal "maps" of neural networks are converging. As vision and language models grow, they measure how close two data points are in more similar ways.[^35] The authors propose that models approach a shared statistical picture of reality and call it the Platonic representation. They also discuss limitations and counterexamples.

This looks like the old question, since separately built things come to resemble each other. The cause is more mundane than a hidden frame. The models see data from the same world, and many of them learn from largely the same material collected from the web and use published methods. In the terms of Ⅲ-1, this is closer to diffusion than to independent emergence. This reading is the present author's, not the paper's.

### 2. The stories GPT-4 wrote

Xu and colleagues at Microsoft Research asked OpenAI's GPT-4 and Meta's LLaMA-3 to write stories again and again. The stories reused the same plot elements across generations, while the elements of human-written stories were rarely echoed. The paper was published in the Proceedings of the National Academy of Sciences* (PNAS) in 2025.[^36]

[*] A journal published by the US National Academy of Sciences.

Acerbi and Stubbersfield ran a transmission-chain experiment on ChatGPT-3, the design in which one person retells a story to the next. Like humans, the model passed on some kinds of content better than others. These were content consistent with gender stereotypes, social content, negative content, threat-related content and biologically counterintuitive content.[^37] The authors suggest this reflects how common such content is in the training data. Here a human attractor of the kind Sperber described is visibly present in a model.[^31]

Perez and colleagues made models retell text to one another in a chain. The texts drifted toward attractor states, more strongly when the instruction was open-ended and more strongly for toxicity, the degree of hateful or aggressive language, than for length. The result depended on the starting text, the instruction, and the model and its size.[^38]

### 3. A model that resembles Western, wealthy societies

Bianchi and colleagues examined Stable Diffusion and DALL·E with everyday prompts, the instructions given to a model. Prompts for basic traits and social roles gave images that treated whiteness as the ideal, occupation prompts amplified racial and gender gaps, and object prompts reflected American norms. The stereotypes persisted when users asked for counter-stereotypical images.[^39]

Atari and colleagues compared language-model responses with cross-cultural data. On cognitive tasks the models most resembled people from WEIRD societies, meaning Western, educated, industrialized, rich and democratic ones, and the resemblance fell as populations lay further from them (a correlation of −.70 on a scale from −1 to 1).[^40] Henrich, Heine and Norenzayan had shown that such populations are often statistical outliers among humans.[^41] Bender and colleagues noted that large web datasets do not represent populations evenly.[^42]

### 4. Two layers

The evidence can be sorted into two layers, and keeping them apart is the main analytic step of this report. The split is conceptual. With the evidence now available the two layers overlap.

<p class="tcap" id="tab3"><b>Table 3</b> Two layers of archetype-like patterns in AI</p>

| | Attractor layer | Skew layer |
|---|---|---|
| Source | Human minds that favor certain stories | Training data and design choices |
| Example | Negative, social and threat content survives retelling | Whiteness and American norms as the default image |
| Is it universal? | Plausibly widespread among humans | No, it follows who wrote and posted online |
| Evidence | Acerbi and Stubbersfield; Perez et al.[^37][^38] | Bianchi et al.; Atari et al.; Bender et al.[^39][^40][^42] |

The mistake in calling AI a collective unconscious is to treat the second layer as if it were the first. What a model returns looks like humanity's common stock. A large part of it is the stock of those who have the most text online. An archetype in Jung's sense is innate and is claimed to hold for all humans. The skew layer is acquired and does not.[^1]

Whether the two layers really separate is not yet visible. Acerbi and Stubbersfield themselves allowed that the content biases a model showed may simply reflect how common such content is in its training data. Then the attractor in human minds and the skew in the data are one lump. A test that would separate them exists. If the same experiment, run with speakers outside the West and with data in other languages, shows the same bias, it belongs to the attractor layer, and if it does not, it belongs to the skew layer.[^37] The studies of universals in song and sound symbolism (Mehr et al., Ćwiek et al.) in Ⅲ-1 are precedents for such a test.[^25][^26] No study in the literature reviewed here applies it to models.

## Ⅴ. People who use the same tools

> [Question] When people use the same tools, how far does their output grow alike, and by what route does the resemblance spread?

The previous chapter looked at how resemblance arises inside models, but output spreads through human hands. This chapter looks at what happens to people who use the same tools and at how that effect closes into a loop.

### 1. Up to five ideas for 293 writers given up to five ideas

Doshi and Hauser ran an online experiment in which 293 writers wrote short stories and 600 evaluators rated them. Writers were assigned to no AI idea, one AI idea, or up to five. Against writers without AI, one idea raised novelty by 5.4% and usefulness by 3.7%, and up to five ideas raised them by 8.1% and 9.0% (Figure 3). Yet the stories also grew more similar to the AI ideas and to the average of the other stories in the same condition.[^43] The authors called it a social dilemma. Each writer gains, and the range of new content across writers narrows.

<figure class="chart" id="fig3">
<figcaption><b>Figure 3</b> Rise in story ratings with AI ideas, against writers without AI (%)</figcaption>
<div class="bars" role="img" aria-label="One AI idea: novelty 5.4, usefulness 3.7. Up to five AI ideas: novelty 8.1, usefulness 9.0">
<div class="br"><span class="bl">1 idea · novelty</span><span class="bt"><i style="width:54%" title="5.4%"></i></span><b>5.4</b></div>
<div class="br"><span class="bl">1 idea · usefulness</span><span class="bt"><i style="width:37%" title="3.7%"></i></span><b>3.7</b></div>
<div class="br"><span class="bl">5 ideas · novelty</span><span class="bt"><i style="width:81%" title="8.1%"></i></span><b>8.1</b></div>
<div class="br hi"><span class="bl">5 ideas · usefulness</span><span class="bt"><i style="width:90%" title="9.0%"></i></span><b>9.0</b></div>
</div>
<p class="src">Source: Doshi and Hauser, Science Advances 10(28), eadn5290 (2024). Bars end at 10. Ratings by 600 evaluators of 293 stories.[^43]</p>
</figure>

Other studies in Table 4 point the same way, though they test different things. Tuning a model on human feedback, in which people score answers and the model is adjusted to match (reinforcement learning from human feedback, RLHF), narrowed output in two of them (Padmakumar and He; Kirk et al.), writing suggestions pulled Indian participants toward Western style (Agarwal et al.), and different models gave strikingly similar answers to open questions, a result Jiang and colleagues called the Artificial Hivemind, a swarm of models answering as one.[^44][^45][^46][^47] Two cautions apply. Most of the tasks are short writing tasks, and the Padmakumar and He comparison uses a single pair of models.[^47]

<p class="tcap" id="tab4"><b>Table 4</b> Studies of homogenization</p>

| Study | Design | Main finding |
|---|---|---|
| Doshi and Hauser (2024)[^43] | 293 writers, 600 evaluators, short stories | Individual ratings rise and stories grow more similar |
| Padmakumar and He (2024)[^47] | Essays with GPT-3, InstructGPT or no model | Diversity falls with InstructGPT, not with GPT-3 |
| Kirk et al. (2024)[^44] | Comparison of tuning stages | Human-feedback tuning generalizes better and narrows output |
| Agarwal et al. (2025)[^45] | 118 participants from India and the US | Suggestions pull writing toward Western styles |
| Jiang et al. (2025)[^46] | 26,000 open-ended queries, 31,250 annotations | Repetition within a model and similarity between models |

### 2. Delve outside the lab

The effect has left the experiment room. Kobak and colleagues analyzed more than 15 million biomedical abstracts from 2010 to 2024 by looking for words whose use jumped. They estimate that at least 13.5% of 2024 abstracts were processed with a language model, and up to 40% in some subgroups.[^48] Liang and colleagues analyzed 1,121,912 papers and preprints from January 2020 to September 2024. They estimate that up to 22% of computer science papers were modified by a language model, against up to 9% for mathematics papers and the Nature portfolio (Figure 4). The methods and periods differ, so the bars should not be compared as one scale.[^49]

<figure class="chart" id="fig4">
<figcaption><b>Figure 4</b> Estimated share of papers touched by language models (%)</figcaption>
<div class="bars" role="img" aria-label="Computer science up to 22, biomedical abstracts at least 13.5, mathematics and Nature portfolio up to 9">
<div class="br hi"><span class="bl">Computer science</span><span class="bt"><i style="width:88%" title="up to 22%"></i></span><b>22</b></div>
<div class="br"><span class="bl">Biomedicine (lower bound)</span><span class="bt"><i style="width:54%" title="at least 13.5%"></i></span><b>13.5</b></div>
<div class="br"><span class="bl">Mathematics, Nature portfolio</span><span class="bt"><i style="width:36%" title="up to 9%"></i></span><b>9</b></div>
</div>
<p class="src">Source: Liang et al., Nature Human Behaviour (2025), up to 22% and up to 9%, 2020–2024. Kobak et al., Science Advances (2025), at least 13.5% of 2024 PubMed abstracts. Different methods and corpora; bars end at 25.[^48][^49]</p>
</figure>

Yakura and colleagues looked at speech to avoid the objection that scientists only use AI to copy-edit. In a corpus of about 360,000 academic YouTube talks and about 770,000 podcast episodes in the revised version, words that ChatGPT favors, such as delve ("dig into"),  comprehend, boast, swift and meticulous, rose abruptly after its release. People who read and talk with models appear to be absorbing their wording.[^50]

### 3. When a model feeds a model

Studies of recommendation systems, the devices that choose what a user is shown next, also document how such a loop closes. Chaney, Stewart and Engelhardt simulated systems trained on data from users already shaped by their own recommendations. User behavior became more uniform and the systems did not become more useful.[^51] Anderson and colleagues studied Spotify listening. Listening driven by recommendations went with lower diversity, and users who grew more diverse did so by moving to self-directed listening.[^52] Bommasani and colleagues found that sharing training data reliably increased outcome homogenization on fairness benchmarks, standard tests on which models are compared. For foundation models, the large general-purpose models trained for many uses, the result was mixed, and the way the model was adapted mattered more than sharing alone.[^53] Sourati and colleagues argued in an opinion piece that models reflect and reinforce dominant styles, and that convergence grows as everyone relies on the same models.[^54]

The extreme case of the loop is the model collapse seen in Ⅱ-5. How fast it runs in practice depends on how much human-written material stays in the mix.

Put together, the feedback loop runs as follows. When people use the same few tools, their output grows alike and its wording spreads, and that output goes back onto the web as the next round of data for models and recommenders. The shape of the loop is that of Sperber's attractor and Kirby's iterated learning, except that one party in the chain is now a machine and the chain runs fast.[^31][^32]

### 4. Reading it as a Zeitgeist

If a Zeitgeist means a mood shared across an age, the loop is a way of making one. Hegel's version needs a spirit outside individuals. The causes the studies above confirm are narrower: tool defaults, tuning choices, skewed data and recommendation design.[^2] The Padmakumar and He drop appeared with one tuned model and not with its untuned predecessor. That is a comparison of one pair of models, so it only points toward a design choice.[^47] The author's view is that the Zeitgeist of the AI age can be described without any outside spirit, as the accumulated effect of shared defaults.

## Ⅵ. Four diffusion models, 245 days

> [Question] May the appearance of similar models within a single year be read as multiple discovery?

The loop was a story about those who use models. Turning to those who build them leaves a fact: similar models appeared at similar times. This chapter asks whether that is the same phenomenon Merton described as multiple discovery.

### 1. The lineage of diffusion models

A diffusion model makes new pictures by mixing noise into images step by step and then running the process in reverse. Sohl-Dickstein and colleagues proposed the original form of this method in 2015.[^55] Song and Ermon proposed in 2019 a separate line toward the same goal,[^56] and Ho, Jain and Abbeel brought it to a practical level of image quality in 2020.[^57] Song and colleagues showed in 2021 that the two lines merge into one mathematical frame.[^58]

Text-to-image systems then arrived in quick succession. The latent diffusion paper of Rombach and colleagues was posted to arXiv on 20 December 2021, the DALL·E 2 preprint on 13 April 2022 and the Imagen preprint on 23 May 2022. Stable Diffusion was released publicly on 22 August 2022 (Figure 5).[^59][^60][^61]

<figure class="chart" id="fig5">
<figcaption><b>Figure 5</b> Days after the first latent diffusion preprint (20 December 2021)</figcaption>
<div class="bars" role="img" aria-label="Latent diffusion 0 days, DALL-E 2 114 days, Imagen 154 days, Stable Diffusion release 245 days">
<div class="br"><span class="bl">Latent diffusion</span><span class="bt"><i style="width:1%" title="0 days"></i></span><b>0</b></div>
<div class="br"><span class="bl">DALL·E 2</span><span class="bt"><i style="width:46.5%" title="114 days"></i></span><b>114</b></div>
<div class="br"><span class="bl">Imagen</span><span class="bt"><i style="width:62.9%" title="154 days"></i></span><b>154</b></div>
<div class="br hi"><span class="bl">Stable Diffusion</span><span class="bt"><i style="width:100%" title="245 days"></i></span><b>245</b></div>
</div>
<p class="src">Source: arXiv:2112.10752, arXiv:2204.06125 and arXiv:2205.11487 (dates of first submission); Stable Diffusion is the date of its public release, not of a paper. Bars end at 245 days.[^59][^60][^61]</p>
</figure>

### 2. Reading it with Merton

The cluster fits Merton's frame, but the independence his cases presuppose is weak.[^29] Jonathan Ho is first author of the 2020 diffusion paper and also an author of Imagen. The lines of work cite one another and appear at the same conferences, and preprints are open to all. People, data and benchmarks moved among laboratories. The simultaneity is a product of shared infrastructure.[^57][^61] Merton's thesis also explains after the fact, and cannot say beforehand which discoveries will come in groups.[^29]

### 3. Can we call now a new Axial Age?

There is also a lesson in the Axial Age dispute. Naming an age first and collecting fitting evidence later weakens when a systematic database is used. Calling the present a new axial age risks the same. This report passes no judgment on such naming. It asks only that the same question about dating and evidence be put to it.

## Ⅶ. Outlook

> [Question] As AI spreads further, which way will these forces push?

Gathering the two layers of resemblance, the feedback loop and the limits of the multiple-discovery reading, one can speak about what comes next, though only conditionally.

The forecasts below are conditional. Each lists its evidence and its weak link.

### 1. A pull toward the average

Several results run the same way. In the experiments of Kirk and colleagues and of Padmakumar and He, models tuned on human feedback narrowed their output, and Doshi and Hauser and Jiang and colleagues saw groups that share tools grow alike.[^43][^47][^44][^46] The retelling chains of Perez and colleagues drifted toward attractors, and the recommendation loops that Chaney and colleagues and Anderson and colleagues examined reduced diversity. If these hold as use grows, the pull toward the average grows and the edges thin.[^38][^51][^52]

### 2. Faster loops

The share of text touched by models is growing, and the 2024 estimates of Kobak and Liang already show large shares in some fields. The more machine-touched text returns to the web, the more it becomes data.[^48][^49] Shumailov and colleagues showed the end of that road under an extreme assumption. Real pipelines mix in human material, so the question is how much is mixed in and how it is kept.[^16]

### 3. Who sets the defaults

The skew layer decides what the average is. Bianchi and colleagues and Atari and colleagues show that it follows the writers who are most present online.[^39][^40] Agarwal and colleagues show an effect on Indian writers.[^45] The author's view is that languages and cultures with a smaller share of training data face the same pull, Korean among them. No study reviewed here measures Korean directly, and this is an inference from the Indian case, to be tested.

### 4. Forces that push back

Three forces work in the other direction. First, choice. Anderson and colleagues found that users who grew more diverse did so by taking control of their own listening, and the same may hold for writing and image tools. Second, the value of human-made material.[^52] Shumailov and colleagues show that models need the original distribution, which gives human-made text and pictures outside the average a reason to be kept. Third, design.[^16] Kirk and colleagues call the trade-off between generalization and diversity an open problem, and Bommasani and colleagues find that adaptation method matters. Both mean the outcome is not fixed.[^44][^53]

<p class="tcap" id="tab5"><b>Table 5</b> Forces and their weak links</p>

| Force | Direction | Evidence | Weak link |
|---|---|---|---|
| Tuning and shared tools | Toward the average | Kirk; Padmakumar and He; Doshi and Hauser[^43][^47][^44] | Mostly short writing tasks |
| Recommendation loops | Toward the average | Chaney; Anderson[^51][^52] | Simulations and one platform |
| Recursive training | Loss of the tails | Shumailov[^16] | Extreme setting |
| User choice | Away from the average | Anderson[^52] | Not tested on generative tools |
| Value of human material | Away from the average | Shumailov[^16] | Market effect is an inference |
| Design and adaptation | Either way | Kirk; Bommasani[^44][^53] | Open research problem |

### 5. The author's view

Three points follow from the evidence. They are judgments and not findings.

First, the archetype is better treated as an attractor than as an inherited box. An attractor can be moved by changing the path along which things are passed. Generative AI adds a fast and wide path, and so the number of rounds needed to settle into an attractor may fall. This carries the convergence seen in the repeated-transmission experiments of Perez et al. over to transmission among people. It is an extrapolation, and no one has measured it yet.[^38]

Second, the sense of the times comes to depend on who designs the defaults. The Zeitgeist model holds that an age speaks through its people, and the loop model holds that a handful of default settings change how many people write. A change to a tuning method, a data mix or a recommendation rule can move many people at once.

Third, the value of work moves. Output near the average becomes cheap and abundant, while what the average does not contain, such as personal experience or local detail, stays scarce. This is a prediction without a measurement behind it.

A practical consequence follows. Diversity can be measured, and it should be, on a schedule. The same prompt can be given in several languages and the spread of answers recorded, and the wording of public writing can be tracked as Kobak and Yakura did.[^48][^50]

## Ⅷ. Conclusion

> [Question] What did the review confirm, and what remains open?

This report asked how archetypes and the Zeitgeist work in the age of generative AI and where they are heading. The results fall into five points.

First, the current data put the issue already at everyday scale. In Korea 44.5% have used generative AI, AI-made tracks passed half of Deezer's daily uploads, and marking rules have taken effect in Korea and the EU.

Second, archetype-like patterns do appear in generative AI. They can be divided conceptually into two layers. One comes from attractors in human minds that models reproduce, and the other comes from data skew and design choices and passes as universal. With the present evidence the layers overlap, and the test that would separate them has not yet been applied to models.

Third, a feedback loop spreads the two layers. When people use the same few tools, their output grows alike, and that output becomes the next round of data. The loop can already be measured in writing and speech.

Fourth, the appearance of generative AI can be read as multiple discovery, but the discoverers shared papers, data and people. The frame explains afterward and cannot predict.

Fifth, if nothing changes, the loop is likely to deepen the average and thin the edges, most of all for languages and cultures with a small share of the data. Choice, preserved human material and design can push back. The direction is conditional, and the evidence for each force is set out in Table 5.

This report has limits. It is a literature review and ran no experiment. Most evidence on homogenization comes from short writing tasks with particular models, and images, other languages and later models may differ. Some sources are preprints, and the opinion piece of Sourati and colleagues is an argument, not a measurement. The estimates of Kobak and Liang rest on word frequencies, so they measure traces and not authorship. The forecasts in Ⅶ are conditional, and Ⅶ-5 is the author's view. Later work could compare output diversity across languages, follow the loop with time-series data on the web, and trace citation and personnel links among laboratories that released similar models.

## References

1. Jung, C. G. "The Archetypes and the Collective Unconscious." *Collected Works*, vol. 9, part 1. Princeton University Press, 1959.
2. Hegel, G. W. F. *Grundlinien der Philosophie des Rechts*. Berlin, 1820.
3. TechCrunch. Report on OpenAI DevDay, Oct. 6, 2025 (800 million weekly ChatGPT users, a company figure).
4. Pew Research Center. Surveys of US adults on use of ChatGPT and other AI chatbots, Feb.–Mar. 2025 and Feb. 2026.
5. 과학기술정보통신부. 「2025 인터넷이용실태조사」. 2026. 3. 31. 발표.
6. Deezer. Statements on the share of AI-generated tracks among daily uploads, Jan. 2025 to July 2026, as reported by Engadget and DJ Mag.
7. Graphite. Analysis of AI-written share of new English-language web articles, as reported by Axios, May 15, 2026.
8. Merriam-Webster. Word of the Year 2025: "slop." Dec. 2025.
9. Republic of Korea. Framework Act on the Development of Artificial Intelligence and Establishment of Trust (in force Jan. 22, 2026).
10. European Union. Regulation (EU) 2024/1689 (AI Act), Article 50; draft code of practice on marking and labelling AI-generated content, Jan. 2026.
11. Spotify. Announcement on AI protections for artists and listeners, Sept. 25, 2025.
12. Bartz v. Anthropic PBC, No. 3:24-cv-05417 (N.D. Cal.), order on fair use (June 2025) and order preliminarily approving class settlement (Sept. 25, 2025).
13. Getty Images (US) Inc. v Stability AI Ltd [2025] EWHC 2863 (Ch), High Court of England and Wales, Nov. 4, 2025.
14. Law Times (법률신문). "AI학습에 왜 우리 기사 쓰나" 방송사들 네이버에 소송. lawtimes.co.kr/news/articleViewAmp.html?idxno=204853
15. Newstomato (뉴스토마토). "AI시대 저작권 두고 법적 공방…지상파 '뉴스는 저작물' VS. 네이버 '보호 대상 아냐'". newstomato.com/ReadNews.aspx?no=1275381
16. Shumailov, Ilia, et al. "AI models collapse when trained on recursively generated data." *Nature* 631, 2024, pp. 755–759.
17. Gerstgrasser, Matthias, et al. "Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data." arXiv:2404.01413, 2024.
18. Hintze, Arend, Frida Proschinger Åström, and Jory Schossau. "Autonomous language-image generation loops converge to generic visual motifs." *Patterns*, published Dec. 19, 2025. doi:10.1016/j.patter.2025.101451
19. Bastian, Adolf. *Der Mensch in der Geschichte*. Leipzig: Otto Wigand, 1860.
20. Campbell, Joseph. *The Hero with a Thousand Faces*. Pantheon Books, 1949.
21. Lévi-Strauss, Claude. *Le Cru et le cuit*. Paris: Plon, 1964.
22. Boyer, Pascal. *Religion Explained: The Evolutionary Origins of Religious Thought*. Basic Books, 2001.
23. Barrett, Justin L., and Melanie A. Nyhof. "Spreading Non-natural Concepts: The Role of Intuitive Conceptual Structures in Memory and Transmission of Cultural Materials." *Journal of Cognition and Culture* 1(1), 2001, pp. 69–100.
24. Brown, Donald E. *Human Universals*. McGraw-Hill, 1991.
25. Mehr, Samuel A., et al. "Universality and diversity in human song." *Science* 366(6468), 2019, eaax0868.
26. Ćwiek, Aleksandra, et al. "The bouba/kiki effect is robust across cultures and writing systems." *Philosophical Transactions of the Royal Society B* 377(1841), 2022, 20200390.
27. Jaspers, Karl. *Vom Ursprung und Ziel der Geschichte*. Zürich: Artemis, 1949.
28. Mullins, Daniel Austin, et al. "A systematic assessment of 'Axial Age' proposals using global comparative historical evidence." *American Sociological Review* 83(3), 2018, pp. 596–626.
29. Merton, Robert K. "Singletons and Multiples in Scientific Discovery." *Proceedings of the American Philosophical Society* 105(5), 1961, pp. 470–486.
30. Ogburn, William F., and Dorothy S. Thomas. "Are Inventions Inevitable? A Note on Social Evolution." *Political Science Quarterly* 37(1), 1922, pp. 83–98.
31. Sperber, Dan. *Explaining Culture: A Naturalistic Approach*. Oxford: Blackwell, 1996.
32. Kirby, Simon, Hannah Cornish, and Kenny Smith. "Cumulative cultural evolution in the laboratory: An experimental approach to the origins of structure in human language." *PNAS* 105(31), 2008, pp. 10681–10686.
33. Sheldrake, Rupert. *A New Science of Life*. London: Blond & Briggs, 1981.
34. Maddox, John. "A book for burning?" *Nature* 293, 1981, p. 245.
35. Huh, Minyoung, Brian Cheung, Tongzhou Wang, and Phillip Isola. "Position: The Platonic Representation Hypothesis." *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 2024. arXiv:2405.07987
36. Xu, Weijia, et al. "Echoes in AI: Quantifying lack of plot diversity in LLM outputs." *PNAS* 122(35), 2025, e2504966122.
37. Acerbi, Alberto, and Joseph M. Stubbersfield. "Large language models show human-like content biases in transmission chain experiments." *PNAS* 120(44), 2023, e2313790120.
38. Perez, Jérémy, et al. "When LLMs Play the Telephone Game: Cumulative Changes and Attractors in Iterated Cultural Transmissions." arXiv:2407.04503
39. Bianchi, Federico, et al. "Easily Accessible Text-to-Image Generation Amplifies Demographic Stereotypes at Large Scale." *FAccT '23*, 2023, pp. 1493–1504. doi:10.1145/3593013.3594095
40. Atari, Mohammad, Mona J. Xue, Peter S. Park, Damián E. Blasi, and Joseph Henrich. "Which Humans?" PsyArXiv preprint, 2023.
41. Henrich, Joseph, Steven J. Heine, and Ara Norenzayan. "The weirdest people in the world?" *Behavioral and Brain Sciences* 33(2–3), 2010, pp. 61–83.
42. Bender, Emily M., Timnit Gebru, Angelina McMillan-Major, and Shmargaret Shmitchell. "On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?" *FAccT '21*, 2021, pp. 610–623.
43. Doshi, Anil R., and Oliver P. Hauser. "Generative AI enhances individual creativity but reduces the collective diversity of novel content." *Science Advances* 10(28), 2024, eadn5290.
44. Kirk, Robert, et al. "Understanding the Effects of RLHF on LLM Generalisation and Diversity." *ICLR 2024*. arXiv:2310.06452
45. Agarwal, Dhruv, Mor Naaman, and Aditya Vashistha. "AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances." *CHI '25*, 2025. doi:10.1145/3706598.3713564
46. Jiang, Liwei, et al. "Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond)." *NeurIPS 2025*, Datasets and Benchmarks Track. arXiv:2510.22954
47. Padmakumar, Vishakh, and He He. "Does Writing with Language Models Reduce Content Diversity?" *ICLR 2024*. arXiv:2309.05196
48. Kobak, Dmitry, et al. "Delving into LLM-assisted writing in biomedical publications through excess vocabulary." *Science Advances*, 2025, eadt3813. doi:10.1126/sciadv.adt3813
49. Liang, Weixin, et al. "Quantifying large language model usage in scientific papers." *Nature Human Behaviour*, 2025. doi:10.1038/s41562-025-02273-8
50. Yakura, Hiromu, et al. "Empirical evidence of Large Language Model's influence on human spoken communication." arXiv:2409.01754
51. Chaney, Allison J. B., Brandon M. Stewart, and Barbara E. Engelhardt. "How Algorithmic Confounding in Recommendation Systems Increases Homogeneity and Decreases Utility." *RecSys '18*, 2018. doi:10.1145/3240323.3240370
52. Anderson, Ashton, Lucas Maystre, Ian Anderson, Rishabh Mehrotra, and Mounia Lalmas. "Algorithmic Effects on the Diversity of Consumption on Spotify." *WWW '20*, 2020, pp. 2155–2165. doi:10.1145/3366423.3380281
53. Bommasani, Rishi, Kathleen A. Creel, Ananya Kumar, Dan Jurafsky, and Percy Liang. "Picking on the Same Person: Does Algorithmic Monoculture lead to Outcome Homogenization?" *NeurIPS 2022*. arXiv:2211.13972
54. Sourati, Zhivar, Alireza S. Ziabari, and Morteza Dehghani. "The Homogenizing Effect of Large Language Models on Human Expression and Thought." arXiv:2508.01491, 2025 (opinion piece, *Trends in Cognitive Sciences*, 2026).
55. Sohl-Dickstein, Jascha, et al. "Deep Unsupervised Learning using Nonequilibrium Thermodynamics." *ICML 2015*, PMLR 37, 2015, pp. 2256–2265.
56. Song, Yang, and Stefano Ermon. "Generative Modeling by Estimating Gradients of the Data Distribution." *Advances in Neural Information Processing Systems* 32, 2019.
57. Ho, Jonathan, Ajay Jain, and Pieter Abbeel. "Denoising Diffusion Probabilistic Models." *Advances in Neural Information Processing Systems* 33, 2020, pp. 6840–6851.
58. Song, Yang, et al. "Score-Based Generative Modeling through Stochastic Differential Equations." *ICLR 2021*. arXiv:2011.13456
59. Rombach, Robin, et al. "High-Resolution Image Synthesis with Latent Diffusion Models." *CVPR 2022*. arXiv:2112.10752
60. Ramesh, Aditya, et al. "Hierarchical Text-Conditional Image Generation with CLIP Latents." arXiv:2204.06125, 2022.
61. Saharia, Chitwan, et al. "Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding." arXiv:2205.11487, 2022.
=== ko
<p class="kw"><span>주제어</span> 원형, 시대정신, 문화적 끌개, 되먹임 고리, 동질화, 동시 발견, 생성형 AI</p>

## Ⅰ. 서론

> [질문] 누가 물어도 비슷한 답이 돌아오는 AI 시대에, 만난 적 없는 사람들이 왜 닮느냐는 오래된 물음은 어떤 모양으로 다시 떠오르는가?

### 1. 문제 제기

서로 오간 적 없는 사회에서 비슷한 신화와 상징이 생겨나고, 멀리 떨어져 사는 사람들이 같은 무렵에 비슷한 생각을 해낸다. 둘을 이어 준 것이 없는데 왜 닮는가. 융은 사람 마음에 미리 깔린 틀이 있기 때문이라고 답했다. 그 틀은 원형*이라 하고, 어머니나 영웅처럼 문화마다 다른 옷을 입고 나타나는 형상은 원형적 이미지라고 따로 불렀으며, 모든 사람이 물려받는다고 본 마음의 층에는 집단무의식**이라는 이름을 붙였다.[^1] 같은 시대 사람들이 닮는 까닭을 이야기할 때는 헤겔이 자주 거론된다. 헤겔은 한 시대의 법과 관습과 철학에 같은 정신이 새겨진다고 보았다. 훗날 시대정신***이라는 이름을 얻은 이 생각대로라면, 한 시대 사람들은 저마다 달리 생각하는 듯해도 같은 흐름 안에 있다.[^2]

[*] 원형: 융이 사람 마음에 미리 깔려 있다고 본 틀로, 어머니나 영웅 같은 인물과 이야기의 밑그림이 된다.
[**] 집단무의식: 개인의 경험에서 생기지 않고 인류 전체가 물려받았다고 융이 본 무의식의 층이다.
[***] 시대정신: 독일어 Zeitgeist의 번역어로, 한 시대 사람들의 생각과 행동을 하나로 묶는 흐름을 가리킨다.

글과 그림, 소리를 새로 만들어 내는 생성형 인공지능(AI)이 퍼지면서 이 질문은 다시 눈앞의 문제가 되었다. 여러 사람이 챗봇에 같은 것을 물으면 비슷한 답을 받고, 이미지 생성기에 '고양이'라고 치면 비슷한 고양이가 나온다. 여러 회사가 같은 해에 비슷한 모델을 내놓기도 한다. 이를 두고 AI가 인류의 집단무의식을 꺼내 보여 준다는 사람도 있고 거꾸로 AI 때문에 모두 같은 생각을 하게 된다는 사람도 있는데, 어느 쪽이든 근거를 따져 보아야 한다.

이 질문을 지금 다루는 데는 까닭이 있다. 생성형 AI는 짧은 기간에 주류 도구로 자리 잡았고, 세상에 공급되는 콘텐츠의 구성도 이미 바뀌었다. 한국과 유럽연합은 AI 생성물 표시 의무를 시행하기 시작했고, 학습 자료와 모델 붕괴, 저품질 콘텐츠의 대량 생산을 두고 논쟁이 한창이다(Ⅱ-4~6).

### 2. 연구 질문

**이 보고서가 묻는 것은 AI 시대에 원형처럼 보이는 패턴과 시대의 공통 감각이 어떻게 생겨나 어디로 가는가이다**. 이 물음을 다시 넷으로 나눈다.

1. 생성형 AI 안에서 원형처럼 보이는 것은 구체적으로 무엇인가?
2. 사람들이 AI를 일상적으로 쓰는 환경에서 시대의 공통 감각은 어떤 길을 거쳐 만들어지는가?
3. 생성형 AI가 등장한 일 자체를, 비슷한 것이 같은 때에 나오는 오래된 현상인 동시 발견으로 읽을 수 있는가?
4. AI가 더 널리 퍼지면 이 힘들은 어느 쪽으로 작용하며, 그렇게 볼 근거는 무엇인가?

### 3. 연구 방법과 범위

이 보고서는 문헌 연구다. 이론은 1차 저작이나 표준 서지를 따랐다. AI에 관한 근거는 학술지와 학회 논문집에 실린 논문으로 한정했고, 논문 공개 사이트 arXiv에 올라온 사전 공개본은 따로 표시했다. 새로 실험하지는 않았으며, 인용한 수치는 모두 원 논문이 보고한 값이다. Ⅱ장에서는 2025~2026년 수치를 조사 통계, 언론이 전한 회사 발표, 판결, 정부 지침으로 나누어 모으고 각각 어디서 나왔는지 밝혔다. 전문 용어는 처음 나올 때 풀어 썼다.

<aside class="term"><b>동질화와 되먹임 고리</b> 동질화는 서로 다른 사람이나 모델이 내놓는 결과물이 점점 닮아 가는 일이다. 되먹임 고리는 결과가 다시 원인으로 돌아와 같은 방향을 더 키우는 순환인데, 이 글에서는 주로 AI가 만든 결과물이 다시 AI의 학습 자료가 되는 순환을 가리킨다.</aside>

필자의 판단이 들어간 대목에는 '필자의 견해'라고 밝혀 연구 결과와 구분했고, 근거의 한계는 Ⅷ에 모았다. 한국어를 대상으로 직접 잰 연구가 드물다는 것도 그 한계 가운데 하나다.

### 4. 이 글을 읽는 순서

글은 현실에서 이론으로, 이론에서 실험으로, 실험에서 전망으로 나아간다.
바쁜 독자는 요약과 표 3, 표 5를 먼저 읽어도 된다. 이 글의 핵심 구분과 전망의 뼈대가 두 표에 들어 있다. 필자의 견해는 따로 표시해 두었으므로 연구 결과만 확인하려는 독자는 그 부분을 건너뛰어도 흐름을 놓치지 않는다.

## Ⅱ. 현황과 최근 쟁점

> [질문] 생성형 AI는 이미 얼마나 쓰이고 있고, 그 결과물은 세상에 얼마나 나와 있으며, 제도와 법원은 어떻게 대응하고 있는가?

**서론의 질문은 현실의 규모를 알고 나서야 무게가 실린다**. 2025~2026년에 AI를 쓰는 사람이 얼마나 늘었고 AI 결과물이 얼마나 쌓였는지부터 살핀다.

### 1. 주간 이용자 8억 명

**생성형 AI는 짧은 기간에 일상의 도구가 되었다**. OpenAI 최고경영자는 2025년 10월 개발자 행사에서 대화형 AI 서비스 ChatGPT의 주간 이용자가 8억 명에 이르렀다고 밝혔다. 다만 회사가 발표한 수치이고 외부에서 검증하지는 않았다.[^3]

조사 기관이 내놓은 수치는 이보다 낮고 조심스럽다. 미국 퓨리서치센터가 2025년 2~3월에 벌인 조사(표본 5,123명)에서 ChatGPT를 써 본 미국 성인은 34%였고, 18~29세에서는 58%였다. 2026년 2월 조사에서는 44%로 올랐지만 이때는 다른 챗봇까지 함께 물었으므로 앞선 조사와 문항이 같지 않다.[^4] 한국에서는 과학기술정보통신부의 「2025 인터넷이용실태조사」(2026년 3월 31일 발표, 2만 2,671가구, 5만 750명)에서 생성형 AI를 써 본 사람이 44.5%로, 전년의 33.3%보다 11.2%포인트 늘었다. 유료로 구독하는 사람은 7.9%였고, 이용한 서비스로는 ChatGPT가 41.8%, Gemini가 9.8%였다(그림 1).[^5]

<figure class="chart" id="fig1">
<figcaption><b>그림 1</b> 생성형 AI를 써 본 성인의 비율 (%)</figcaption>
<div class="bars" role="img" aria-label="한국 2024년 33.3, 한국 2025년 44.5, 미국 2025년 34, 미국 2026년 44">
<div class="br"><span class="bl">한국 2024</span><span class="bt"><i style="width:66.6%" title="33.3%"></i></span><b>33.3</b></div>
<div class="br hi"><span class="bl">한국 2025</span><span class="bt"><i style="width:89%" title="44.5%"></i></span><b>44.5</b></div>
<div class="br"><span class="bl">미국 2025</span><span class="bt"><i style="width:68%" title="34%"></i></span><b>34</b></div>
<div class="br"><span class="bl">미국 2026</span><span class="bt"><i style="width:88%" title="44%"></i></span><b>44</b></div>
</div>
<p class="src">자료: 과학기술정보통신부, 2025 인터넷이용실태조사(2026.3.31). Pew Research Center(2025.6, 2026). 한국은 생성형 AI 전반, 미국은 2025년 ChatGPT, 2026년 챗봇 이용 경험을 묻는 문항이라 같은 눈금으로 견줄 수 없다. 막대 길이는 50%를 끝으로 한다.[^4][^5]</p>
</figure>

### 2. 하루 9만 곡

쓰는 사람이 늘면 세상에 나오는 글과 소리의 구성도 바뀐다. 음악 스트리밍 업체 Deezer는 자사에 올라오는 곡 가운데 AI가 만든 곡이 얼마나 되는지 공개해 왔다. 탐지 도구를 들인 2025년 1월에 10%이던 비율이 2025년 9월에는 28%, 2026년 4월에는 44%로 올랐고, 2026년 7월에는 하루 약 9만 곡으로 전체 업로드의 절반을 넘겼다(그림 2). 회사는 이 곡들이 전체 재생에서 차지하는 몫은 1~3%에 그치며, AI 곡의 재생 가운데 최대 85%를 부정 재생으로 보고 수익 배분에서 뺐다고 했다. 모두 회사 발표를 언론이 옮긴 수치다.[^6]

<figure class="chart" id="fig2">
<figcaption><b>그림 2</b> Deezer 하루 업로드 중 AI 생성 곡의 비율 (%)</figcaption>
<div class="bars" role="img" aria-label="2025년 1월 10, 2025년 9월 28, 2026년 4월 44, 2026년 7월 50 초과">
<div class="br"><span class="bl">2025.1</span><span class="bt"><i style="width:20%" title="10%"></i></span><b>10</b></div>
<div class="br"><span class="bl">2025.9</span><span class="bt"><i style="width:56%" title="28%"></i></span><b>28</b></div>
<div class="br"><span class="bl">2026.4</span><span class="bt"><i style="width:88%" title="44%"></i></span><b>44</b></div>
<div class="br hi"><span class="bl">2026.7</span><span class="bt"><i style="width:100%" title="50% 초과"></i></span><b>&gt;50</b></div>
</div>
<p class="src">자료: Deezer 발표, Engadget(2026.4)과 DJ Mag 보도 인용. 2025년 9월 값은 완전히 AI가 만든 곡 기준으로 보도되었고 정의는 시점마다 다를 수 있다. 막대 길이는 50%를 끝으로 한다.[^6]</p>
</figure>

웹에 올라오는 글도 같은 방향으로 움직인다. 웹 분석 업체 Graphite는 웹을 통째로 긁어 모은 공개 자료 Common Crawl에서, 새로 올라온 영어 기사 가운데 AI가 쓴 것으로 판정되는 비중을 추정했다. 그 비중은 2024년 11월에 절반을 넘었고, 2026년 3월까지 살핀 후속 분석에서는 2025년 초부터 절반 안팎에 머물렀다. 같은 분석에서 구글 검색에 노출된 기사는 86%가 사람이 쓴 글이었다. 탐지 도구가 얼마나 정확한지를 두고 논란이 있으니 이 값은 추정치로 읽어야 한다. 학술 논문을 대상으로 한 추정은 Ⅴ-2에서 다룬다.[^7]

이런 흐름을 부르는 말도 생겼다. 미국 메리엄웹스터 사전은 2025년 올해의 단어로 슬롭(slop)을 고르고, AI로 대량 생산한 저품질 디지털 콘텐츠라고 풀이했다.[^8]

### 3. 인공지능 기본법이 시행되던 해

한국은 2026년 1월 22일부터 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」(이하 AI기본법)을 시행했다. 생성형 AI로 만든 결과물에는 AI가 만들었다고 표시해야 하고, 실제와 구분하기 어려운 딥페이크, 즉 AI로 만든 진짜 같은 가짜 영상과 음성에는 사람이 알아볼 수 있는 표시를 붙여야 한다. 과태료는 최대 3천만 원이고, 과태료를 물리지 않고 안내만 하는 계도 기간을 적어도 1년 둔다.[^9]

유럽연합 인공지능법(EU AI Act) 제50조에는 생성물 표시를 비롯한 투명성 의무가 담겨 있으며, 법률 사무소들의 해설에 따르면 2026년 8월 2일부터 적용된다. 이미 시장에 나온 시스템은 기계가 읽을 수 있는 표시 의무를 2026년 12월 2일까지 유예받았다는 해설도 있다. 이행을 돕는 행동강령은 2025년 12월 17일에 첫 초안이 나왔고, 2026년 7월에 최종본이 집행위원회의 적합 확인을 받았다.[^10]

법보다 플랫폼이 먼저 움직였다. Spotify는 2025년 9월 25일, 지난 12개월 동안 스팸 트랙을 7,500만 개 넘게 지웠다고 밝히면서 스팸 필터 도입, 허락받지 않은 음성 모방 제한, AI 사용 여부를 알리는 음악 업계 디지털 데이터 교환 표준(DDEX) 지원을 발표했다.[^11]

<p class="tcap" id="tab1"><b>표 1</b> AI 생성물을 둘러싼 제도와 플랫폼의 대응</p>

| 주체 | 시기 | 내용 |
|---|---|---|
| 한국 인공지능 발전과 신뢰 기반 조성 등에 관한 기본법[^9] | 2026.1.22 시행 | 결과물 표시 의무, 딥페이크는 사람이 알아볼 표시, 과태료 최대 3천만 원, 계도 기간 1년 이상 |
| 유럽연합 인공지능법 제50조[^10] | 2026.8.2 적용 | 생성물 표시와 투명성 의무, 행동강령 최종본 적합 확인(2026.7) |
| Spotify[^11] | 2025.9.25 발표 | 스팸 트랙 7,500만 개 이상 제거, 스팸 필터, 음성 모방 제한, AI 공개 표준 지원 |

### 4. 15억 달러 합의

학습 자료를 어디서 가져왔느냐는 법정에서도 다툼거리가 되었다. 미국 작가들이 Anthropic을 상대로 낸 Bartz 사건에서 판사는 2025년 6월, AI 학습 자체는 공정 이용, 곧 저작권자의 허락 없이도 쓸 수 있는 예외에 해당한다고 보면서도 해적판 사이트에서 책을 확보한 방식은 위법하다고 판단했다. 2025년 9월 25일에는 15억 달러 규모의 합의안을 예비 승인했는데, 책 한 권에 약 3,000달러꼴이다.[^12] 영국 고등법원은 2025년 11월 4일, Getty Images가 그림 생성 AI 회사 Stability AI를 상대로 낸 소송에서 대체로 Stability AI의 손을 들어 주었다. 모델이 저작물을 저장하지 않으므로 법에서 말하는 침해 복제물로 볼 수 없다는 이유였고, 상표 청구만 아주 좁은 범위에서 받아들여졌다. Getty는 학습 자체를 문제 삼은 청구를 재판 도중에 철회했다.[^13]

한국에서는 지상파 3사(KBS·MBC·SBS)가 2025년 1월 네이버를 상대로 소송을 냈다. 네이버가 자사 AI 모델인 하이퍼클로바 계열을 학습시키면서 뉴스 기사를 허락 없이 썼다며 손해배상과 학습 금지를 청구했다. 네이버는 시사보도용 뉴스가 저작권법의 보호 대상이 아니라고 맞섰고, 방송사들은 기사 공급 계약을 포털 노출을 전제로 맺었으니 AI 학습까지 포함하지는 않는다고 주장했다. 2025년 11월에 두 번째 변론이 열렸고, 보도 시점까지 사건은 변론 단계에 머물러 있었다.[^14][^15]

**세 사건은 나라도 쟁점도 다르지만, 무엇을 학습시켰느냐가 법적 질문이 되었다는 데서는 같다**. 소송이 허락과 대가를 따진다면, 치우침 겹에서 따지는 것은 누구의 글이 많이 들어갔느냐다.

<aside class="term"><b>치우침 겹</b> AI가 되풀이하는 패턴 가운데 사람 마음의 성향과는 상관없이 학습 자료와 설계 선택에서 비롯한 부분이다. 온라인에 글을 많이 남긴 사람들을 따라가므로 모든 사람에게 들어맞지는 않는다. 자세한 내용은 Ⅳ-4에서 다룬다.</aside>

### 5. 모델은 실제로 붕괴하는가

**모델 붕괴란 AI가 AI의 결과물을 거듭 학습하다가 흔한 것만 남기고 드물게 나오던 것을 잊어버리는 현상을 말한다**. Shumailov 연구진은 2024년, 모델이 이전 모델의 출력으로 학습을 거듭하면 원래 분포의 꼬리, 곧 드문 사례가 사라진다고 보고했다.[^16] 같은 해 Gerstgrasser 연구진은 조건을 바꿔 실험했다. AI가 만든 합성 자료가 사람이 쓴 실제 자료를 밀어내고 그 자리를 차지하면 붕괴 쪽으로 가지만, 실제 자료는 그대로 두고 합성 자료를 곁에 쌓아 가면 붕괴를 피할 수 있었다. 두 연구는 설정이 달랐고, 그 뒤로 쟁점은 자료를 어떻게 구성하느냐로 옮겨 갔다.[^17]

### 6. 엘리베이터 음악이 된 그림

이미지에서도 같은 현상이 측정되었다. Hintze 연구진은 2025년 12월 Patterns에 실은 논문에서, 그림 생성 모델 Stable Diffusion XL이 그린 그림을 이미지 설명 모델 LLaVA가 글로 옮기고 그 설명으로 다시 그림을 그리게 하는 순환을 자동으로 돌렸다. 온도 설정을 달리한 순환 700개를 각각 100회씩 돌리자, 출발점이 제각각이어도 결과는 12가지 주된 소재로 모였다. 저자들은 이를 시각적 엘리베이터 음악이라고 불렀다. 모델 쌍을 바꿔도 결과는 같은 식으로 수렴했으며, 보도에 소개된 소재로는 폭풍 속 등대와 고딕 성당이 있다.[^18]

### 7. 속도가 이론에 던지는 질문

현황 자료를 나란히 놓고 보면 수치 자체보다 변화의 속도가 눈에 띈다. Deezer가 밝힌 AI 곡 비중은 2025년 1월 10%에서 2025년 9월 28%, 2026년 4월 44%로 올랐다.[^6] 달 수로 나누어 보면 처음 여덟 달 동안 월평균 2.3포인트, 다음 일곱 달 동안에도 월평균 2.3포인트씩 늘어 증가세가 거의 일정하고, 2026년 7월에 절반을 넘겼다는 발표도 같은 추세선 위에 놓인다. 한국에서 생성형 AI를 써 본 사람의 비율도 한 해 사이에 11.2포인트 올랐다.[^5] 두 수치는 조사 방식이 달라 한 눈금에 올려 비교할 수 없지만, 둘 다 몇 달 단위로 움직인다는 데서는 같다. 다만 Deezer의 값은 회사 발표여서 시점마다 정의가 달랐을 수도 있다.

이 속도를 두고 이론에 물어야 할 것이 세 가지 있다. 닮은 결과물이 늘어나는 원인이 사람의 마음에 있는지 자료에 있는지, 닮은 결과물이 다시 자료가 되는 순환이 얼마나 빨리 도는지, 비슷한 모델이 비슷한 때에 나온 일을 우연으로 볼 수 있는지다.

## Ⅲ. 이론적 배경

> [질문] 교류 없이 닮는 현상을 설명하려는 이론들은 무엇에 기대고, 어디서 비판을 받는가?

**현황을 보면 AI 결과물은 이미 흔하고, 그것들이 서로 닮았다는 데를 두고 논쟁이 벌어지고 있다**. 이 닮음을 읽어 내려면 사람들 사이의 닮음을 설명해 온 이론부터 알아야 하므로, 이 장에서는 그 이론들과 거기에 따라붙은 비판을 정리한다.

### 1. 교류가 없는 사람들이 닮는 이유

칼 구스타프 융은 개인의 무의식 아래에 모든 사람이 함께 가진 층이 있다고 보고 이를 집단무의식이라 불렀다. 이 층에 타고난 틀이 원형이며, 어머니나 현명한 노인이 그 예다. 융은 원형을 내용이 비어 있는 틀로 보았다. 사람이 물려받는 것은 그림을 그려 내는 능력이고, 그림은 저마다의 경험이 채운다.[^1]

<figure class="plate" id="pl1">
<img src="img/02-three-figures.jpg" data-pt="50,50,20,46" data-print="photo/issue01/print/02-three-figures_print_gray.jpg" alt="두 팔을 가슴께에 모은 세 점의 서 있는 인물상. 키클라데스 대리석, 일본 토제, 잉카 은제" loading="lazy">
<figcaption><b>도판 1</b> 왼쪽부터 키클라데스 대리석 여인상(기원전 2600~2400년), 일본 도구(土偶) 토제 인형(연대 미상), 잉카 은제 여인상(1400~1533년).</figcaption>
<p class="src">소장: 메트로폴리탄미술관, 소장번호 68.148 / 1978.346 / 1979.206.336. Gifts of Christos G. Bastis, 1968; Mr. and Mrs. Jerome Koizim, 1978; The Michael C. Rockefeller Memorial Collection, Bequest of Nelson A. Rockefeller, 1979. 출처: metmuseum.org/art/collection/search/255275, metmuseum.org/art/collection/search/53625, metmuseum.org/art/collection/search/312558. 퍼블릭 도메인(CC0, 메트 오픈 액세스). 인쇄판은 원본을 흑백으로 처리했다.</p>
</figure>

민족학자 아돌프 바스티안은 1860년, 인류에게는 공통된 기본 관념이 있고 지역마다 환경이 거기에 다른 옷을 입힌다고 썼다.[^19] 신화학자 조지프 캠벨은 1949년에 세계의 영웅 신화를 견주어 보고 모두 떠남과 시련과 귀환이라는 같은 틀을 따른다고 분석했다.[^20] 구조주의 인류학자 클로드 레비스트로스는 신화끼리 닮는 까닭을, 날것과 익힌 것 같은 대립으로 세상을 정리하는 정신의 구조에서 찾았다.[^21]

인지종교학은 종교적 관념을 뇌가 평소에 하는 일로 설명한다. 이 분야를 대표하는 인지인류학자 파스칼 보이어는 숨은 층을 가정하지 않는다. 말하는 나무처럼 직관을 살짝 어기는 생각은 기억하기도 쉽고 남에게 전하기도 쉽다고 볼 뿐이다.[^22] 배럿과 니호프의 실험에서 미국 대학생 48명은 낯선 민담을 읽고 나서, 기대를 어기는 항목을 평범한 항목보다 더 잘 기억했다.[^23]

원형을 끌어들이지 않고 설명하는 길도 두 가지가 더 있다. 하나는 사람의 몸과 환경이 비슷하니 출생과 죽음이 누구에게나 같은 재료를 준다는 설명이고, 다른 하나는 기록되지 않은 접촉이 있었다고 보는 전파론이다. 보편성을 살핀 경험 연구들은 공통의 몸이라는 설명과 어긋나지 않는다. 그런데 인지종교학이나, 원형을 빈 틀로 본 융의 설명과도 어긋나지 않으니 어느 쪽이 맞는지 가려 주지는 못한다.

도널드 브라운은 알려진 모든 사회에서 발견되는 특징을 모아 목록을 만들었다.[^24] Mehr 연구진은 조사한 사회 어디에서나 음악을 찾아냈고, 음악은 사회와 사회 사이보다 한 사회 안에서 더 크게 달랐다고 보고했다.[^25] Ćwiek 연구진은 9개 어족(같은 뿌리에서 갈라진 언어 묶음)에 속한 25개 언어, 10개 문자 체계의 화자를 대상으로 부바/키키 효과를 실험했다. 둥근 도형에는 '부바', 뾰족한 도형에는 '키키'라는 이름을 붙이는 경향인데, 이 경향은 실험에 참여한 모든 화자에게서 나타났다.[^26]

<p class="tcap" id="tab2"><b>표 2</b> 교류 없는 유사성을 설명하는 이론</p>

| 이론 | 핵심 주장 | 주된 비판 |
|---|---|---|
| 융의 원형[^1] | 인류가 공유하는 타고난 틀이 상징을 만든다. | 반증하기 어렵고 공통의 몸이나 전파와 구분하기 어렵다. |
| 바스티안의 기본 관념[^19] | 공통의 기본 관념이 지역마다 다른 모습을 띤다. | 기본 관념의 목록을 경험으로 확정할 수 없다. |
| 캠벨의 단일신화[^20] | 영웅 신화는 떠남, 시련, 귀환의 틀을 가진다. | 틀에 맞는 사례를 골랐다는 지적이 있다. |
| 레비스트로스의 구조주의[^21] | 신화는 정신이 쓰는 대립 구조를 반영한다. | 구조가 분석자의 해석에서 나왔을 수 있다. |
| 인지종교학 | 직관을 조금 어기는 생각이 기억과 전달에 유리하다. | 초기 실험이 좁은 집단에 기댔다. |
| 공통의 몸과 전파론 | 같은 몸과 환경, 또는 알려지지 않은 접촉이 닮음을 낳는다. | 사례마다 증거로 가려야 한다. |

### 2. 축의 시대에서 150건의 동시 발명까지

철학자 카를 야스퍼스는 기원전 800년에서 200년 사이를 축의 시대라고 불렀다. 중국의 공자와 노자, 인도의 붓다, 그리스의 소크라테스, 이스라엘의 예언자들이 이렇다 할 교류도 없이 비슷한 윤리적 사유를 내놓았다는 관찰에서 나온 이름이다.[^27] Mullins 연구진은 세계 여러 사회의 역사 자료를 모은 세샤트(Seshat) 데이터베이스에서 아프로-유라시아 자료를 골라 이 주장을 시험했다. 축의 특징으로 꼽히던 요소들은 해당 지역에 수백 년, 때로는 수천 년 앞서 나타나 있었고, 연구진은 한 시기 한 지역에 갇힌 축의 시대는 성립하지 않는다고 결론지었다.[^28]

헤겔은 『법철학』(1820) 서문에서 철학이란 자기 시대를 사유로 붙잡은 것이라고 썼다. 헤겔이 말하는 한 시대의 정신은 가족과 시민사회와 국가의 제도와 관습에 실현된 객관정신이다. 개인을 세계정신의 도구로 보는 대목은 『역사철학 강의』에 나오는데, 이 정신을 개인 밖에 있는 행위자로 읽을지 사람들이 함께 따르는 규범의 실천으로 읽을지를 두고 해석이 갈린다.[^2]

사회학자들은 1920년대에 벌써 이 질문을 붙들었다. Ogburn과 Thomas는 1922년, 서로 다른 사람들이 따로따로 같은 발명이나 발견을 해낸 사례를 약 150건 모아 목록으로 만들었다.[^30] 로버트 머튼은 1961년에 과학에서는 여러 사람이 각자 같은 발견을 하는 일이 흔하다고 주장했다. 필요한 지식이 쌓이고 나면 여러 사람 앞에 한꺼번에 발견의 길이 열린다는 설명이다.[^29]

### 3. 문화적 끌개

인지인류학자 댄 스퍼버는 1996년, 이야기와 생각은 전해질 때마다 조금씩 바뀌는데 그 변화가 특정한 모양 쪽으로 쏠린다고 제안했다. 그 모양을 끌개*라고 부른다. 사람이 기억하고 말하고 믿기 쉬운 모양이 끌개가 되며, 직관을 살짝 어기는 생각이 그런 예다.[^31]

[*] 끌개: 수학과 물리에서 계가 시간이 지나며 모여드는 상태를 이르는 말을 문화 연구가 빌려 쓴 것이다. 영어로는 attractor다.

Kirby, Cornish, Smith는 이를 실험실에서 보여 주었다. 참가자는 앞사람이 만든 인공 언어를 배워 다음 사람에게 넘겼다. 누구도 설계하지 않았는데 세대를 거듭하면서 언어에 구조가 생겼고, 그 구조를 빚은 것은 언어를 전한 사람들의 습관이었다.[^32]

이 보고서는 끌개를 원형 대신 쓰는 작업 개념으로 삼는다. 생성형 AI가 하는 일이 대규모로 전달하고 다시 쓰는 일이기 때문이다. 비슷한 모양이 되풀이된다는 관찰은 받아들이되, 내용이 담긴 상을 물려받는다는 주장은 덜어 낸다. 스퍼버의 끌개도 진화한 인지 성향을 전제로 하니 타고난 것을 통째로 걷어 내지는 않는다.

### 4. 형태 공명

생물학자 루퍼트 셸드레이크는 1981년에 자연의 형태가 거리를 뛰어넘어 작용하는 장을 타고 전해진다고 제안했다.[^33] 같은 해 『네이처』는 편집장 존 매덕스가 쓴 사설 「태워야 할 책인가」에서 이 책을 사이비 과학이라고 불렀다.[^34] 시험할 수 있는 기제가 없으므로 이 보고서에서는 가설로 다루지 않는다.

### 5. 이론을 AI에 대 보는 기준

앞의 이론들은 저마다 다른 것을 예측한다. 그 차이를 AI에 대 볼 기준으로 바꿔 두면 뒤에 나올 실험 결과를 읽기가 쉽다.

융의 원형은 원인을 사람 마음에서 찾는다. 이 입장을 따르면 AI가 내놓는 닮음은 사람이 쓴 글에 이미 담겨 있던 틀이 되살아난 것이므로, 언어와 문화가 달라도 같은 틀이 나와야 한다. 공통의 몸과 환경을 앞세우는 설명도 예측은 같은데 원인을 몸의 경험에 둔다. 전파론은 닮음이 접촉과 공유에서 생긴다고 보므로, 같은 자료와 같은 방법을 쓰는 모델끼리 더 닮고 자료가 다르면 서로 갈라져야 한다. 문화적 끌개는 그 중간에 있다. 사람 마음의 성향이 전달되는 사이에 증폭된다고 보기 때문에, 전달 사슬이 길고 빠를수록 닮음이 짙어진다고 예측한다.

세 예측은 모두 시험해 볼 수 있다. 다른 언어와 문화의 자료로 같은 실험을 해도 닮음이 유지되는지, 같은 자료를 함께 쓰는 모델끼리 더 닮는지, 전달을 되풀이할수록 수렴이 빨라지는지를 보면 된다.

### 6. 이론마다 약한 고리

예측을 세 갈래로 세운 김에 이론마다 가장 약한 곳이 어디인지도 적어 둔다. 융의 원형은 반증하기 어렵다는 비판을 받는다. 무엇이 나오든 타고난 틀의 흔적이라고 말할 수 있어서다. AI에 적용하면 이 약점은 더 커진다. 모델이 내놓는 패턴은 사람이 쓴 글에서 왔으니 원형처럼 보이는 것은 어디서나 나오지만, 그것이 타고난 틀인지 글에 밴 습관인지 가를 방법이 없다. 전파론은 거꾸로 너무 쉽게 맞는다. 같은 자료로 학습한 모델이 닮는 것은 당연한 일이라서, 전파론이 들어맞았다는 관찰은 좀처럼 새롭지 않다.

이 글이 문화적 끌개를 작업 개념으로 고른 것도 그래서다. 끌개는 닮음의 원인을 사람 마음의 성향과 전달 과정이 주고받는 작용으로 나누어 놓기 때문에, 전달 경로를 바꾸는 실험으로 시험할 수 있다. 시험할 수 있는 개념이 앞의 두 개념보다 AI 연구에 잘 맞는다. 다만 **끌개로도 그 성향이 정말 사람 마음에서 왔는지, 그런 성향을 담은 글이 많아서 모델이 배운 것인지는 가려내지 못한다**. Ⅳ-4에서 두 겹이 겹친다고 쓴 대목이 바로 이 한계를 가리킨다.

## Ⅳ. AI 안의 원형

> [질문] 생성형 AI가 되풀이해 내놓는 패턴 가운데 원형이라 부를 만한 것은 무엇이고, 그것은 어디서 왔는가?

이론들은 닮음의 원인을 타고난 틀, 공통의 몸, 전파로 나누어 설명해 왔다. 이 장에서는 모델이 내놓는 닮음이 그 가운데 어느 쪽에 가까운지를 실험 결과를 가지고 따진다.

### 1. 모델들이 닮아 간다

Huh, Cheung, Wang, Isola는 신경망(AI가 정보를 처리하는 계산 구조) 내부의 지도가 서로 닮아 간다는 연구들을 모아 정리했다. 시각 모델과 언어 모델은 커질수록 두 데이터가 얼마나 가까운지를 점점 더 비슷하게 잰다. 저자들은 모델들이 현실을 담은 공통의 통계적 그림에 함께 다가간다고 보고 이를 플라톤적 표상이라 불렀으며, 그 한계와 반례도 함께 다루었다.[^35]

따로 만든 것들이 서로 닮는다는 데서 오래된 질문과 모양은 같은데, 원인은 숨은 틀보다 훨씬 평범하다. 모델들은 같은 세계에서 나온 데이터를 보고, 상당수는 웹에서 모은 대체로 같은 자료로 학습하며 공개된 방법을 쓴다. 앞의 분류에 넣자면 같은 세계를 본다는 원인은 공통의 몸과 환경에, 같은 자료와 방법을 나눠 쓴다는 원인은 전파에 가깝다. 이 해석은 필자의 것이며 논문에는 이런 말이 없다.

### 2. GPT-4가 쓴 이야기

Microsoft Research의 Xu 연구진은 OpenAI의 GPT-4와 Meta의 LLaMA-3에 이야기를 거듭 쓰게 했다. 둘 다 방대한 문장을 학습해 글을 읽고 쓰는 대규모 언어 모델이다. 모델은 여러 번 써도 같은 줄거리 요소를 되풀이했지만, 사람이 쓴 이야기에서는 요소가 거의 겹치지 않았다. 이 연구는 2025년 미국국립과학원회보*(PNAS)에 실렸다.[^36]

[*] 미국국립과학원이 내는 학술지다.

Acerbi와 Stubbersfield는 ChatGPT-3로 전달 사슬 실험을 했다. 들은 이야기를 다음 사람에게 다시 들려주는 방식인데, 모델도 사람처럼 특정한 내용을 더 잘 전했다. 성별 고정관념에 맞는 내용, 사회적 내용, 부정적 내용, 위협과 관련된 내용, 생물학적으로 직관을 어기는 내용이 그랬다. 저자들은 학습 데이터에 그런 내용이 흔해서일 수 있다고 보았다.[^37] 사람의 끌개가 모델에서 되풀이된 것인지, 그런 내용이 많은 자료를 모델이 흉내 낸 것인지는 이 실험만으로는 알 수 없다.[^31]

Perez 연구진은 여러 모델이 글을 차례로 이어 받아 다시 쓰게 했다. 글은 끌개 상태 쪽으로 흘러갔는데, 지시가 열려 있을수록 끌림이 강했고 글 길이보다 독성(혐오와 공격성의 정도)에서 더 강하게 나타났다. 결과는 처음 글과 지시, 모델과 모델 크기에 따라 달랐다.[^38]

### 3. 서구 부유 사회를 닮은 모델

Bianchi 연구진은 Stable Diffusion과 DALL·E에 일상적인 지시문(프롬프트)을 넣어 결과를 살폈다. 기본 성질이나 사회적 역할을 물으면 백인을 이상형으로 삼는 그림이 나왔고, 직업을 물으면 인종과 성별 격차가 더 벌어졌으며, 사물을 물으면 미국식 규범이 드러났다. 고정관념을 거스르는 그림을 달라고 따로 주문해도 고정관념은 그대로 남았다.[^39]

Atari 연구진은 언어 모델의 응답을 여러 문화권의 자료와 견주었다. 인지 과제에서 모델은 WEIRD 사회, 즉 서구적이고(Western) 교육 수준이 높고(Educated) 산업화되고(Industrialized) 부유한(Rich) 민주(Democratic) 사회의 사람들과 가장 비슷했다.[^40] 세계가치조사 문항에 모델이 한 응답을 49개국 사람들과 견주었을 때는 미국과 문화적 거리가 먼 나라일수록 닮은 정도가 낮았다(상관계수 −.70). 사고방식을 묻는 삼항 과제에서는 네덜란드, 핀란드, 스웨덴, 아일랜드 응답자와 가장 비슷했다. Henrich, Heine, Norenzayan은 이런 집단이 인류 전체로 보면 통계적으로 예외인 경우가 많다는 것을 이미 밝혔다.[^41] Bender 연구진도 대규모 웹 데이터가 인구를 고르게 대표하지 못한다고 지적했다.[^42]

### 4. 두 겹으로 나누어 보기

이 보고서는 근거를 두 겹으로 나누어 본다. 다만 이 구분은 개념상의 것이고, 지금까지 나온 증거에서는 두 겹이 섞여 있다.

<p class="tcap" id="tab3"><b>표 3</b> AI 안의 원형 같은 패턴, 두 겹</p>

| | 끌개 겹 | 치우침 겹 |
|---|---|---|
| 출처 | 특정한 이야기에 끌리는 사람 마음 | 학습 자료와 설계 선택 |
| 예 | 부정적이고 사회적이고 위협적인 내용이 다시 말하기에서 살아남는다. | 백인과 미국 규범이 기본 이미지가 된다. |
| 보편적인가 | 사람들 사이에 널리 퍼져 있을 가능성이 있다. | 아니다. 온라인에 글을 올린 사람들을 따른다. |
| 근거 | Acerbi·Stubbersfield, Perez 외[^37][^38] | Bianchi 외, Atari 외, Bender 외[^39][^40][^42] |

AI를 집단무의식이라 부르는 사람은 흔히 둘째 겹을 첫째 겹으로 착각한다. 모델이 돌려주는 것은 인류가 함께 가진 재고처럼 보이지만, 그 상당 부분은 온라인에 글을 가장 많이 남긴 사람들의 재고다. 융은 원형이 타고나며 모든 사람에게 해당한다고 했는데, 치우침 겹은 살면서 생기고 모든 사람에게 해당하지도 않는다.[^1]

그러나 **두 겹이 실제로 나뉘는지는 아직 확인되지 않았다**. Acerbi와 Stubbersfield도 모델이 보인 내용 편향이 학습 자료에 그런 내용이 흔해서 생겼을 수 있다고 보았다. 그렇다면 사람 마음의 끌개와 자료의 치우침은 한 덩어리로 엉켜 있다. 둘을 가를 시험은 있다. 서구 바깥 화자와 다른 언어의 자료로 같은 실험을 해서 같은 편향이 나오면 끌개 쪽이고, 나오지 않으면 치우침 쪽이다.[^37] 노래와 소리의 보편성 연구(Mehr 외, Ćwiek 외)가 이런 시험의 선례인데, 이 글이 살핀 문헌 가운데 모델에 이 시험을 적용한 연구는 없었다.[^25][^26]

### 5. 세 시험에 비춘 결과

세 시험에 지금까지 나온 결과를 대 보면, 끝까지 가 본 시험은 하나도 없다.

다른 언어와 문화에서도 닮음이 유지되는지는 거의 시험되지 않았다. Atari 연구진은 모델이 WEIRD 사회에 가장 가깝다고 보고했고,[^40] Bianchi 연구진은 이미지가 미국의 규범을 따른다고 보고했다.[^39] 두 결과 모두 닮음이 특정 집단을 따른다는 해석에 힘을 싣는다. 그러나 서구 바깥 화자에게서도 같은 내용 편향이 나오는지 직접 잰 연구는 이 글이 살핀 문헌에 없다.

같은 자료를 쓰는 모델끼리 더 닮는지는 일부만 시험되었다. Bommasani 연구진은 학습 데이터를 공유하면 결과가 더 많이 일치한다고 보고했지만 파운데이션 모델에서는 결과가 엇갈렸고,[^53] Jiang 연구진은 서로 다른 모델들이 놀랄 만큼 비슷한 답을 냈다고 보고했다.[^47] 둘을 합치면 자료를 공유할수록 닮음이 커지는 방향은 맞지만, 얼마나 커지는지는 모델을 어떻게 맞추느냐에 크게 달려 있다.

전달을 되풀이할수록 수렴이 빨라지는지는 가장 많이 시험되었다. Perez 연구진의 사슬은 끌개 상태로 흘렀고,[^38] Acerbi와 Stubbersfield의 모델은 사람처럼 특정한 내용을 더 잘 전했다.[^37] 끌개 설명과 맞아떨어지는 결과다. 하지만 저자들이 지적했듯 학습 자료에 그런 내용이 흔했을 수도 있으므로 전파론으로도 같은 결과를 설명할 수 있다.

**이 결과들을 모아 보아도 지금의 증거로는 어느 한 이론을 고를 수 없다**. 끌개 설명은 반복 전달 시험에서, 전파 설명은 자료 공유 시험에서 가장 좋은 성적을 내고, 융식 설명은 언어와 문화를 바꾼 시험에서 근거가 가장 빈약하다. 필자가 보기에 Ⅳ-4에서 두 겹이 겹친다고 한 말은 구체적으로 이런 상태를 가리킨다.

### 6. 한국어 화자에게 이 결과가 뜻하는 것

한국어로 직접 잰 연구가 드문 것은 한계지만, 이미 나온 결과 가운데 한국어 화자가 눈여겨볼 대목을 골라 볼 수는 있다. 아래는 모두 필자의 견해이며 검증이 필요한 가설이다.

한국에서 생성형 AI를 써 본 성인은 44.5%에 이르고,[^5] 이용한 서비스 가운데 ChatGPT가 41.8%를 차지해 쓰는 도구가 몇몇 서비스에 몰려 있다.[^5] 도구가 몰릴수록 같은 기본값이 더 많은 사람에게 닿는다. 고리가 돌 조건은 한국에서도 이미 갖춰져 있다.

모델이 WEIRD 사회의 사람들과 가장 비슷하다는 결과를 한국어 화자에게 대 보면 두 가지 경우를 생각할 수 있다.[^40] 한국어 자료가 영어보다 적은 만큼 모델이 영어권의 틀을 한국어로 옮겨 말할 수도 있고, 한국어 자료 안에서도 온라인에 글을 많이 쓰는 집단의 말투가 기본값이 될 수도 있다. 인도 참가자들이 서구식 문체로 끌려갔다는 결과를 보면 첫째 경우는 실제로 일어날 수 있다.[^46]

한국어는 사정이 다를 수도 있다. 한국은 인터넷이 일찍 퍼졌고 온라인 글쓰기도 두터운 편이라, 자료가 적은 언어들 가운데서는 한국어 자료가 많은 축에 들 수 있다. 다만 이를 뒷받침할 수치를 이 글이 살핀 문헌에서 찾지 못했으므로 가능성으로만 적어 둔다. **한국어에서 닮음이 얼마나 강한지는 같은 질문을 한국어와 영어로 던져 답이 얼마나 퍼지는지 견주어 보아야 알 수 있다**.

## Ⅴ. 같은 도구를 쓰는 사람들

> [질문] 사람들이 같은 도구를 쓰면 결과물은 얼마나 닮아 가고, 그 닮음은 어떤 길로 번지는가?

앞 장에서는 모델 안에서 닮음이 생기는 모습을 보았는데, 결과물은 사람 손을 거쳐 퍼진다. 이 장에서는 같은 도구를 쓰는 사람들에게 무슨 일이 일어나는지, 그 효과가 어떻게 고리로 이어지는지 살핀다.

### 1. 아이디어 다섯 개를 받은 작가 293명

Doshi와 Hauser는 작가 293명에게 짧은 이야기를 쓰게 하고 평가자 600명에게 평가를 맡기는 온라인 실험을 했다. 작가들은 AI 아이디어를 받지 않는 조건, 하나 받는 조건, 최대 다섯 개까지 받는 조건에 나뉘어 배정되었다. AI 없이 쓴 이야기에 비해 아이디어를 한 개 받은 조건은 새로움이 5.4%, 유용성이 3.7% 높게 평가되었고, 다섯 개까지 받은 조건은 새로움이 8.1%, 유용성이 9.0% 높았다(그림 3). 그러나 **이야기들은 AI 아이디어를 닮아 갔고, 같은 조건에서 쓴 다른 이야기들과도 더 비슷해졌다**. 저자들은 이를 사회적 딜레마라고 불렀다. 작가 한 사람 한 사람은 이득을 보는데, 작가 전체로 보면 새로운 내용의 폭이 좁아진다.[^43]

<figure class="chart" id="fig3">
<figcaption><b>그림 3</b> AI 아이디어를 받은 이야기의 평가 상승폭, AI 없는 조건 대비 (%)</figcaption>
<div class="bars" role="img" aria-label="아이디어 1개: 새로움 5.4, 유용성 3.7. 최대 5개: 새로움 8.1, 유용성 9.0">
<div class="br"><span class="bl">1개 · 새로움</span><span class="bt"><i style="width:54%" title="5.4%"></i></span><b>5.4</b></div>
<div class="br"><span class="bl">1개 · 유용성</span><span class="bt"><i style="width:37%" title="3.7%"></i></span><b>3.7</b></div>
<div class="br"><span class="bl">5개 · 새로움</span><span class="bt"><i style="width:81%" title="8.1%"></i></span><b>8.1</b></div>
<div class="br hi"><span class="bl">5개 · 유용성</span><span class="bt"><i style="width:90%" title="9.0%"></i></span><b>9.0</b></div>
</div>
<p class="src">자료: Doshi and Hauser, Science Advances 10(28), eadn5290 (2024). 막대 길이는 10을 끝으로 한다. 평가자 600명이 이야기 293편을 평가했다.[^43]</p>
</figure>

표 4에 모은 다른 연구들도 같은 방향을 가리키지만 시험한 내용은 저마다 다르다. 사람이 답에 점수를 매겨 모델을 다듬는 방법(인간 피드백 기반 강화학습, 이하 RLHF)으로 조정하면 출력의 폭이 좁아졌고(Padmakumar와 He, Kirk 외), 글쓰기 제안 기능은 인도 참가자의 글을 서구식 문체 쪽으로 끌어당겼으며(Agarwal 외), 서로 다른 모델이 열린 질문에 놀랄 만큼 비슷한 답을 내놓았다.[^44][^45][^46] Jiang 연구진은 이 마지막 현상, 즉 서로 다른 모델이 한 무리처럼 같은 답을 내는 현상을 Artificial Hivemind라고 불렀다.[^47] 다만 두 가지는 감안해야 한다. 과제가 대부분 짧은 글쓰기였고, Padmakumar와 He의 비교는 모델 한 쌍에 기대고 있다.[^44]

<p class="tcap" id="tab4"><b>표 4</b> 동질화를 살핀 연구</p>

| 연구 | 설계 | 주요 결과 |
|---|---|---|
| Doshi·Hauser (2024)[^43] | 작가 293명, 평가자 600명, 짧은 이야기 | 개인 평가는 오르고 이야기들은 서로 비슷해졌다. |
| Padmakumar·He (2024)[^44] | GPT-3, InstructGPT, 모델 없음으로 에세이 작성 | InstructGPT에서만 다양성이 줄었다. |
| Kirk 외 (2024)[^45] | 조정 단계별 비교 | 사람 피드백 조정은 일반화가 낫고 출력은 좁아진다. |
| Agarwal 외 (2025)[^46] | 인도·미국 참가자 118명 | 제안이 글을 서구식 문체로 끌었다. |
| Jiang 외 (2025)[^47] | 열린 질의 2만 6천 개, 주석 3만 1,250개 | 한 모델 안의 반복과 모델 사이의 유사성 |

### 2. 연구실 밖의 delve

효과는 실험실 밖에서도 나타났다. Kobak 연구진은 2010년부터 2024년까지 나온 생의학 초록 1,500만 건 이상을 살펴 쓰임새가 갑자기 늘어난 낱말을 찾았고, 2024년 초록의 최소 13.5%가 언어 모델의 손을 거쳤으며 일부 하위 집단에서는 그 비율이 40%에 이른다고 추정했다.[^48] Liang 연구진은 2020년 1월부터 2024년 9월까지 나온 논문과 사전 공개본 1,121,912건을 분석해, 컴퓨터과학 논문은 최대 22%, 수학 논문과 Nature 계열 학술지 논문은 최대 9%를 언어 모델이 고쳐 쓴 것으로 추정했다(그림 4). 두 연구는 방법과 기간이 달라 막대를 한 눈금으로 견줄 수 없다.[^49]

<figure class="chart" id="fig4">
<figcaption><b>그림 4</b> 언어 모델의 손을 탄 것으로 추정되는 논문 비중 (%)</figcaption>
<div class="bars" role="img" aria-label="컴퓨터과학 최대 22, 생의학 초록 최소 13.5, 수학과 Nature 계열 최대 9">
<div class="br hi"><span class="bl">컴퓨터과학</span><span class="bt"><i style="width:88%" title="최대 22%"></i></span><b>22</b></div>
<div class="br"><span class="bl">생의학(하한)</span><span class="bt"><i style="width:54%" title="최소 13.5%"></i></span><b>13.5</b></div>
<div class="br"><span class="bl">수학, Nature 계열</span><span class="bt"><i style="width:36%" title="최대 9%"></i></span><b>9</b></div>
</div>
<p class="src">자료: Liang 외, Nature Human Behaviour (2025), 최대 22%와 최대 9%, 2020~2024년. Kobak 외, Science Advances (2025), 2024년 PubMed 초록의 최소 13.5%. 방법과 자료가 다르다. 막대 길이는 25를 끝으로 한다.[^48][^49]</p>
</figure>

과학자들이 AI로 문장만 다듬은 것 아니냐는 반론을 피하려고, Yakura 연구진은 글 대신 말을 살폈다. 개정판 기준으로 유튜브 학술 강연 약 36만 건과 팟캐스트 약 77만 회분을 보니, ChatGPT가 즐겨 쓰는 영어 낱말인 delve('파고들다'), comprehend, boast, swift, meticulous 같은 말이 ChatGPT 출시 뒤 갑자기 늘어 있었다. 사람들이 모델의 말투를 받아들였다고 읽을 수 있다. 다만 학술 강연은 원고를 읽는 경우가 많으므로, 말투를 받아들인 것인지 AI로 다듬은 원고를 소리 내어 읽은 것인지는 따로 가려 보아야 한다.[^50]

### 3. 모델이 모델을 먹일 때

이런 고리가 어떻게 닫히는지는 추천 시스템, 즉 이용자가 볼 만한 것을 골라 보여 주는 장치를 다룬 연구에서도 확인된다. Chaney, Stewart, Engelhardt의 모의실험에서 시스템이 자기 추천에 영향을 받은 사용자의 자료로 다시 학습하자, 사용자의 행동은 더 획일적으로 바뀌었는데 시스템의 쓸모는 늘지 않았다.[^51] Anderson 연구진이 분석한 Spotify 청취 기록에서도 추천을 따라 듣는 사람들은 듣는 음악의 다양성이 낮았고, 듣는 폭이 넓어진 사용자는 스스로 골라 듣는 쪽으로 옮겨 간 사람들이었다.[^52]

Bommasani 연구진은 같은 문제로 모델들을 견주는 공정성 벤치마크에서 학습 데이터를 공유할수록 결과가 같아지는 정도가 꾸준히 커진다고 보고했다. 여러 용도에 쓰려고 크게 학습한 범용 모델인 파운데이션 모델에서는 결과가 엇갈렸는데, 자료를 공유했느냐보다 모델을 어떻게 맞췄느냐가 더 크게 작용했다.[^53] Sourati 연구진은 의견 논문에서, 모델은 지배적인 문체를 반영하고 강화하며 모두가 같은 모델에 기댈수록 수렴이 커진다고 논증했다.[^54]

이 고리가 끝까지 가면 모델 붕괴에 이른다. 실제로 얼마나 빨리 그리 되는지는 사람이 쓴 자료가 얼마나 섞이느냐에 달려 있다.

이를 이어 붙이면 되먹임 고리*가 도는 모습이 그려진다. 사람들이 같은 몇 가지 도구를 쓰면 결과물이 비슷해지고 말투가 퍼진다. 그 결과물이 웹으로 돌아가 모델과 추천 시스템의 다음 학습 자료가 된다. 모양은 스퍼버의 끌개나 Kirby의 반복 학습과 같고, 다른 점은 사슬의 한 고리를 기계가 맡게 되었다는 데 있다. 이 사슬이 앞선 매체 시대보다 빨리 도는지는 아직 잰 자료가 없다.[^31][^32]

[*] 되먹임 고리: 제어공학에서 출력이 입력으로 돌아와 작동을 바꾸는 구조를 이르는 말이다. 영어로는 feedback loop다.

### 4. 시대정신으로 읽기

시대정신을 한 시대가 함께 가진 분위기라는 뜻으로 좁혀 쓴다면, 이 고리는 그 분위기를 만드는 여러 경로 가운데 하나다. 이렇게 **좁혀 쓸 때 헤겔의 개념에서 무엇이 빠지는지도 밝혀 둔다**. 헤겔의 정신을 개인 밖의 행위자로 읽는다면 빠지는 것은 바로 그 행위자다. 위 연구들에서 확인되는 원인은 그보다 좁아서, 도구의 기본값과 조정 방식, 치우친 자료, 추천 설계 정도다.[^2] Padmakumar와 He가 본 다양성 감소는 조정을 거친 모델 하나에서만 나타났고 조정 전 모델에서는 나타나지 않았다. 비교한 모델이 한 쌍뿐이므로 원인이 설계 선택에 있다는 것도 짐작에 머문다.[^44] 필자는 AI 시대의 시대정신을 바깥의 정신 없이도 설명할 수 있다고 본다. 공유된 기본값이 쌓여 생긴 효과로 보면 된다.

헤겔의 시대정신과 되먹임 모델은 같은 현상을 서로 다른 순서로 설명한다. 헤겔은 시대의 정신이 먼저 있고 개인이 그것을 드러낸다고 본다. 되먹임 모델에서는 개인의 선택이 먼저 있고, 그 선택들이 같은 도구와 자료를 거치면서 한 가지 분위기로 굳는다. 두 설명은 원인의 방향에서 갈린다. 앞의 설명대로라면 분위기가 선택을 낳고, 뒤의 설명대로라면 선택이 분위기를 낳는다.

이 차이에 따라 무엇을 할 수 있느냐도 달라진다. **분위기가 선택을 낳는다고 보면 개인이 할 수 있는 일은 별로 없다**. 선택이 분위기를 낳는다고 보면 도구의 기본값을 바꾸거나 다른 도구를 고르는 일이 분위기를 바꾸는 수단이 된다. Padmakumar와 He의 비교에서 조정 방식 하나로 다양성이 갈린 결과는 뒤의 설명에 힘을 싣는다.[^44] 모델 한 쌍에서 나온 차이라 일반화하기는 이르지만, 시대정신이라는 말을 쓸 때는 그 말이 원인의 방향을 어떻게 가정하는지 따져 보는 편이 안전하다. 필자가 보기에 AI 시대의 분위기를 다루는 글 대부분은 이 가정을 밝히지 않은 채 첫째 설명을 따르고 있다.

### 5. 닮음의 값을 누가 치르는가

Doshi와 Hauser의 결과를 보면 개인과 집단의 이해가 엇갈린다. 작가 한 사람에게는 AI 아이디어를 받는 편이 이득이다. 이야기가 더 새롭고 쓸모 있다는 평가를 받았기 때문이다.[^43] 그런데 이득을 보는 사람이 늘수록 이야기들의 폭은 좁아진다. 폭을 좁히려고 도구를 쓰는 작가는 없으니, 저마다 합리적으로 고른 결과가 모여 집단의 손실이 된다. 경제학에서 공유지의 비극이라 부르는 구조와 닮았다.

Agarwal 연구진의 결과에 따르면 이 손실은 고르게 나뉘지도 않는다. 같은 제안 기능이 미국 참가자에게는 효율을 더 크게 높여 주었고, 인도 참가자에게는 서구식 문체를 따르게 했다.[^46] 이익은 기본값에 가까운 사람에게 더 많이 돌아가고, 기본값에 맞추는 비용은 기본값에서 먼 사람이 더 많이 치른다.

필자는 고리가 저절로 멈추기 어려운 까닭을 여기서 찾는다. 도구를 쓰는 사람 눈에는 이득이 보이고, 닮음이 낳는 손실은 집단 수준에서만 보인다. 손실을 재는 사람이 없으면 선택을 바꿀 이유도 생기지 않는다. Ⅶ-5에서 다양성을 정기적으로 재자고 제안한 것도 이 때문이다.

### 6. 공급과 소비의 간격

생성량과 이용량을 나란히 놓으면 닮음이 얼마나 퍼졌는지 가늠할 눈금이 두 가지 생긴다. 얼마나 만들어졌는가와, 얼마나 읽히고 쓰였는가이다.

Deezer에서 AI 곡은 하루 업로드의 절반을 넘었지만 전체 재생에서는 1~3%에 그쳤다.[^6] 업로드와 재생 사이가 이만큼 벌어져 있다면, 만들어진 닮음이 그대로 사람들에게 가 닿았다고 볼 수는 없다. 학술 논문은 사정이 다르다. 컴퓨터과학 논문의 최대 22%, 생의학 초록의 최소 13.5%가 언어 모델의 손을 거친 것으로 추정되는데,[^48][^49] 논문은 읽히고 인용되어 다시 연구의 재료가 되므로 만들어진 양이 곧 쓰인 양에 가깝다.

**고리가 얼마나 빨리 도는지는 이 차이에 달려 있다고 볼 수 있다**. 만들어지기만 하고 소비되지 않는 결과물은 되먹임 고리를 돌리지 못하고, 읽히고 인용되고 학습 자료로 다시 수집되는 결과물이 고리를 돌린다. 필자는 앞으로 닮음을 걱정할 때 가장 먼저 볼 숫자가 얼마나 소비되고 재사용되느냐라고 본다. 음악 스트리밍은 앞의 경우에, 학술 출판은 뒤의 경우에 가까우니, 같은 AI라도 영역에 따라 고리가 도는 속도는 다를 수 있다.

## Ⅵ. 확산 모델 네 곳이 245일 안에 나온 과정

> [질문] 비슷한 모델이 한 해 안에 잇따라 나온 일을 동시 발견으로 읽어도 되는가?

고리는 모델을 쓰는 쪽에서 벌어지는 일이었다. 모델을 만든 쪽으로 눈을 돌리면 비슷한 모델이 비슷한 때에 나왔다는 사실이 보이는데, 이 장에서는 그것이 머튼이 말한 동시 발견과 같은 현상인지 따진다.

### 1. 확산 모델의 계보

확산 모델은 그림에 잡음을 단계적으로 섞었다가 그 과정을 거꾸로 밟아 가며 새 그림을 만들어 내는 방식이다. 이 방식의 원형은 2015년 Sohl-Dickstein 연구진이 제안했다.[^55] Song과 Ermon은 2019년에 같은 목표를 다른 길로 좇는 계열을 내놓았다.[^56] 2020년에는 Ho, Jain, Abbeel이 Sohl-Dickstein의 방식을 다듬어 실제로 쓸 만한 그림을 만들어 냈고, 이 방식이 Song과 Ermon의 계열과 맞닿아 있다는 것도 짚었다.[^57] 2021년 Song 연구진은 두 계열이 같은 수학적 틀로 합쳐진다는 것을 보였다.[^58]

그 뒤로 텍스트-이미지 시스템이 잇따라 나왔다. Rombach 연구진의 잠재 확산 논문이 2021년 12월 20일 arXiv에 올라왔고,[^59] DALL·E 2의 사전 공개본이 2022년 4월 13일에, Imagen의 사전 공개본이 2022년 5월 23일에 뒤를 이었다. Stable Diffusion은 2022년 8월 22일에 공개되었다(그림 5).[^60][^61]

<figure class="chart" id="fig5">
<figcaption><b>그림 5</b> 잠재 확산 논문 첫 공개(2021년 12월 20일) 이후 경과 일수</figcaption>
<div class="bars" role="img" aria-label="잠재 확산 0일, DALL-E 2 114일, Imagen 154일, Stable Diffusion 공개 245일">
<div class="br"><span class="bl">잠재 확산</span><span class="bt"><i style="width:1%" title="0일"></i></span><b>0</b></div>
<div class="br"><span class="bl">DALL·E 2</span><span class="bt"><i style="width:46.5%" title="114일"></i></span><b>114</b></div>
<div class="br"><span class="bl">Imagen</span><span class="bt"><i style="width:62.9%" title="154일"></i></span><b>154</b></div>
<div class="br hi"><span class="bl">Stable Diffusion</span><span class="bt"><i style="width:100%" title="245일"></i></span><b>245</b></div>
</div>
<p class="src">자료: arXiv:2112.10752, arXiv:2204.06125, arXiv:2205.11487(최초 제출일). Stable Diffusion은 모델 공개일을 쓴다. 막대 길이는 245일을 끝으로 한다.[^59][^60][^61]</p>
</figure>

### 2. 머튼의 틀로 읽기

이 무리는 머튼의 틀에 들어맞지만, 머튼의 사례들이 전제하는 독립성은 여기서 약하다.[^29] 조너선 호는 2020년 확산 논문의 제1저자이면서 Imagen의 저자이기도 하다. 연구 갈래들은 서로를 인용하고 같은 학회에 나오며, 사전 공개본은 누구나 읽을 수 있고, 사람과 데이터와 벤치마크가 연구소 사이를 오갔다. 이렇게 공유된 지식 기반은 머튼이 동시 발견을 설명할 때 내세운 근거 그 자체다. 이 사례에서 무너지는 것은 발견자들이 서로의 작업을 모른 채 같은 곳에 이르렀다는 조건이고, 그래서 동시 발견이라는 범주에 넣기 어렵다.[^57][^61] 게다가 머튼의 주장은 사후 설명이라서 어떤 발견이 무리 지어 나올지를 미리 말해 주지 못한다.[^29]

### 3. 지금을 새 축의 시대라 불러도 되나

축의 시대 논쟁에서 얻을 교훈도 있다. 이름부터 붙이고 맞는 증거를 나중에 모은 주장은 체계적인 데이터베이스로 다시 검증하자 잘 들어맞지 않았다. 지금을 새로운 축의 시대라고 부를 때도 같은 위험이 따른다. 이 보고서는 그 이름이 옳은지는 따지지 않고, 시기와 증거를 묻는 같은 질문을 던져야 한다는 것만 지적해 둔다.

### 4. 간격으로 읽는 동시성

그림 5의 간격을 하나씩 뜯어 보면 동시성의 성격이 달리 보인다. 잠재 확산 논문이 나오고 114일 뒤에 DALL·E 2의 사전 공개본이, 그로부터 40일 뒤에 Imagen의 사전 공개본이, 다시 91일 뒤에 Stable Diffusion의 모델 공개가 이어졌다.[^59][^60][^61] 가장 짧은 간격은 40일이다. 앞선 결과를 읽고 모델을 새로 만들어 논문까지 내기에는 짧은 시간이므로, 필자는 두 작업이 각자 같은 방향으로 이미 진행되고 있었을 가능성이 크다고 추정한다. 245일에 걸친 전체 흐름은 사정이 다르다. 그만한 시간이면 앞선 공개가 뒤의 작업에 영향을 주고도 남는다.

머튼의 틀로 읽으면 현상에 붙일 이름과 견줄 대상을 얻지만 인과는 잃는다. '왜 지금인가'라는 물음에 동시 발견이라는 말은 지식이 쌓였기 때문이라고만 답할 뿐, 그 지식을 누가 어떤 경로로 쌓았는지는 묻지 않게 만든다. 앞에서 연구 갈래의 인용 관계와 연구소 사이의 인력 이동을 짚은 것은 그 빈칸을 메우려는 뜻이었다.

### 5. 비유가 가리는 것

동시 발견 논의는 AI를 둘러싼 말들을 따져 보는 데도 쓸모가 있다. AI가 인류의 집단무의식을 드러낸다는 말이나 AI가 정해진 시대의 필연이라는 말은 둘 다 숨은 틀이나 시대의 뜻을 앞세운다. 앞의 검토에 비추면 이런 말이 가리는 것이 두 가지 있다.

하나는 사람의 선택이다. 무슨 자료로 학습시키고 어떤 방식으로 조정하고 어떤 도구를 쓸지는 사람이 정하는데, 시대가 말한다는 표현은 이 결정을 내린 사람을 지운다. 다른 하나는 비용이 어떻게 나뉘느냐다. 닮음의 손실은 기본값에서 먼 쪽에 더 쏠리는데도, 집단무의식이라고 하면 모두가 같은 몫을 나눠 가진 듯이 들린다. **두 비유는 시적이지만, 누가 무엇을 정했고 누가 비용을 치르는지 묻기 어렵게 만든다**.

그렇다고 비유를 버릴 필요는 없다. 끌개처럼 시험할 수 있는 꼴로 바꾸면 비유도 연구의 도구가 된다. 이 글이 원형과 시대정신을 작업 개념으로 고쳐 쓴 것도 그래서다.

## Ⅶ. 앞으로의 전망

> [질문] AI가 더 퍼지면 이 힘들은 어느 쪽으로 작용하는가?

앞의 세 장에서 살핀 것을 모아 앞날을 내다본다.

아래 전망에는 모두 조건이 붙어 있으므로, 전망마다 근거와 약한 고리를 함께 적는다.

### 1. 평균으로 쏠리는 경향

여러 결과가 같은 방향을 가리킨다. Kirk 연구진과 Padmakumar·He의 실험에서는 사람의 피드백으로 조정한 모델의 출력이 좁아졌고, Doshi·Hauser와 Jiang 연구진은 같은 도구를 쓴 집단이 서로 닮아 가는 것을 보았다.[^43][^44][^45][^47] Perez 연구진의 다시 말하기 사슬은 끌개로 흘러갔고, Chaney 연구진과 Anderson 연구진이 살핀 추천 고리는 다양성을 줄였다. **사용이 늘어도 이 결과들이 그대로 유지된다면 평균 쪽으로 쏠리는 힘은 커지고 가장자리는 얇아진다**.[^38][^51][^52]

### 2. 빨라지는 고리

언어 모델의 손을 거친 글의 비중은 늘어나고 있으며, Kobak과 Liang의 2024년 추정을 보면 일부 분야에서는 그 비중이 이미 크다. 기계의 손을 거친 글이 웹으로 많이 돌아올수록 그 글이 다음 자료가 된다.[^48][^49] Shumailov 연구진은 극단적인 가정 아래에서 그 길이 어디서 끝나는지 보여 주었다. 실제 학습에서는 사람이 쓴 자료를 섞으므로, 얼마나 섞고 어떻게 지키느냐가 관건이다.[^16]

### 3. 기본값을 누가 정하는가

무엇이 평균이 되는지는 치우침 겹이 정한다. Bianchi 연구진과 Atari 연구진은 그 평균이 온라인에 글을 가장 많이 남긴 사람들을 따른다는 것을 보였고,[^39][^40] Agarwal 연구진은 인도 작성자들이 실제로 영향을 받는다는 것을 보였다.[^46] 필자는 학습 자료에서 비중이 작은 언어와 문화도 같은 쏠림을 겪으리라고 보며, 한국어도 여기에 든다. 다만 이 보고서가 검토한 연구 가운데 한국어를 직접 잰 것은 없다. 인도 사례에서 끌어낸 추론이므로 검증을 거쳐야 한다.

### 4. 반대 방향의 힘

반대쪽으로 미는 힘도 셋 있다. 첫째는 선택이다. Anderson 연구진의 분석에서 듣는 폭이 넓어진 사용자는 스스로 골라 듣는 쪽으로 옮겨 간 사람들이었고, 글과 이미지 도구에서도 그럴 수 있다.[^52] 둘째는 사람이 만든 자료의 값이다. Shumailov 연구진은 모델에 원래 분포가 필요하다는 것을 보였으니, 평균 바깥에 있는 사람 손으로 만든 글과 그림을 지켜야 할 이유가 생긴다.[^16] 셋째는 설계다. Kirk 연구진은 일반화와 다양성 사이에서 균형을 잡는 일을 아직 풀리지 않은 문제로 남겼고, Bommasani 연구진은 모델을 맞추는 방법이 결과를 크게 좌우한다고 보았다.[^45][^53]

<p class="tcap" id="tab5"><b>표 5</b> 힘의 방향과 약한 고리</p>

| 힘 | 방향 | 근거 | 약한 고리 |
|---|---|---|---|
| 조정과 도구 공유 | 평균 쪽 | Kirk, Padmakumar·He, Doshi·Hauser[^43][^44][^45] | 대부분 짧은 글쓰기 과제 |
| 추천 고리 | 평균 쪽 | Chaney, Anderson[^51][^52] | 모의실험과 한 플랫폼 |
| 재귀 학습 | 꼬리 소실 | Shumailov[^16] | 극단적 설정 |
| 이용자의 선택 | 평균 반대쪽 | Anderson[^52] | 생성 도구에서는 검증 전 |
| 사람 자료의 값 | 평균 반대쪽 | Shumailov[^16] | 시장 효과는 추론 |
| 설계와 조정 방법 | 양쪽 모두 | Kirk, Bommasani[^45][^53] | 열린 연구 과제 |

### 5. 필자의 견해

근거에서 끌어낼 수 있는 판단이 세 가지 있는데, 모두 필자의 것이다.

첫째, 원형은 물려받은 상자보다 끌개로 보는 편이 낫다. 끌개는 전달 경로가 바뀌면 움직이는데, 생성형 AI는 여기에 빠르고 넓은 경로를 하나 더 보탰다. 그러면 끌개로 수렴하기까지 거치는 반복 횟수가 줄어들 수 있다. Perez 외의 반복 전달 실험에서 나타난 수렴을 사람 사이의 전달로 옮겨 놓은 추정이며, 아직 실제로 잰 사람은 없다.[^38]

둘째, 시대의 감각은 기본값을 누가 설계하느냐에 달려 있다. **되먹임의 눈으로 보면 소수가 정한 기본 설정이 많은 사람의 말투를 바꾼다**. 이 기본 설정을 헤겔이 말한 제도와 관습의 오늘날 판본으로 읽을 여지도 있다. 조정 방식이든 자료 구성이든 추천 규칙이든 하나만 바뀌어도 많은 사람이 한꺼번에 움직일 수 있다.

셋째, 어떤 작업이 값지게 여겨지는지가 바뀐다. 평균에 가까운 결과물이 흔해지면 개인의 경험이나 지역의 세부처럼 모델이 평균에 담아내지 못하는 것의 값이 상대적으로 오를 수 있다. 아직 측정값이 없는 예측이다.

실천으로 이어지는 결론도 하나 있다. 다양성은 잴 수 있으니 정기적으로 재야 한다. 같은 질문을 여러 언어로 던져 답이 얼마나 퍼지는지 기록하고, 공개된 글의 말투를 Kobak이나 Yakura처럼 추적하면 된다.[^48][^50]

### 6. 전망을 시험하는 방법

전망은 틀릴 수 있어야 의미가 있다. 그래서 전망마다 어떤 관찰이 나오면 틀린 것으로 볼지 적어 둔다.

**평균으로 쏠린다는 전망은, 같은 과제를 사람과 모델에 시켜 얻은 결과물의 폭이 시간이 지나도 좁아지지 않으면 틀린 것으로 본다**. Doshi와 Hauser의 설계를 그대로 가져다 쓸 수 있다.[^43] 고리가 빨라진다는 전망은 논문과 웹 글에서 언어 모델 특유의 낱말이 차지하는 비중이 계속 오르는지 보면 되는데, Kobak 연구진과 Yakura 연구진이 이미 그 방법을 마련해 두었다.[^48][^50] 비중이 작은 언어가 더 크게 영향을 받는다는 견해는, 같은 질문을 여러 언어로 던져 답의 퍼짐을 견주었을 때 한국어의 퍼짐이 영어와 다르지 않으면 기각된다. 사람 자료의 값이 오른다는 견해는, 사람이 만든 결과물의 가격이나 수요가 평균에 가까운 결과물보다 낮아지면 틀렸다고 보아야 한다.

네 기준은 모두 이미 있는 연구 설계로 잴 수 있다. 같은 설계를 되풀이해 시계열로 쌓아 가기만 하면 된다.

### 7. 세 갈래로 그려 보는 앞날

표 5의 힘들을 조합하면 앞날을 세 갈래로 그려 볼 수 있다. 무엇이 오리라고 예언하려는 뜻은 없고, 어떤 조건이 어떤 결과로 이어지는지 필자의 견해로 정리해 본 것이다.

첫째 갈래는 수렴이다. 사람들이 몇 안 되는 도구를 계속 쓰고, 그 도구가 사람의 피드백으로 거듭 조정되며, 거기서 나온 결과물이 다시 학습 자료로 쌓이는 조건이 한꺼번에 갖춰지면 이리로 간다. 이때 닮음은 시간이 갈수록 짙어진다. 모델 붕괴라는 극단까지 가지는 않더라도 평균에 가까운 결과물이 흔해지고 가장자리의 것은 점점 눈에 띄지 않게 된다.

둘째 갈래는 정체다. 사람이 만든 자료를 실제 자료로 계속 섞어 넣고, 이용자가 도구를 골라 쓰는 폭이 유지되면 이리로 간다. Gerstgrasser 연구진이 보았듯 합성 자료가 실제 자료 곁에 쌓이는 한 붕괴는 피할 수 있고,[^17] Anderson 연구진의 분석에서도 스스로 골라 듣는 사용자는 다양성을 지켰다.[^52] 닮음이 더 깊어지지는 않지만 이미 생긴 닮음은 그대로 남는다.

셋째 갈래는 분기다. 도구가 여러 갈래로 나뉘고 모델마다 맞추는 방식이 달라서, 한 도구 안에서는 닮음이 짙어지고 도구와 도구 사이에서는 갈라지는 경우다. 그러면 한 사회의 평균이 도구를 쓰는 집단마다 따로 생긴다. Kirk 연구진이 일반화와 다양성 사이의 균형을 아직 풀리지 않은 문제로 남겨 둔 것을 보면 이 갈래도 열려 있다.[^45]

**세 갈래 가운데 어디로 갈지는 선택에 달렸다**. 어떤 도구를 쓸지, 어떤 자료를 지킬지, 어떤 조정 방식을 고를지가 갈래를 정한다. Ⅶ-6에서 반증 기준을 정해 둔 것도 그래서다. 지표가 오르는지 내리는지를 지켜보면 지금 어느 갈래에 서 있는지 알 수 있다.

## Ⅷ. 결론

> [질문] 앞의 검토로 무엇이 확인되었고, 무엇이 아직 풀리지 않았는가?

이 보고서는 원형과 시대정신이 생성형 AI 시대에 어떻게 작동하고 어디로 가는지를 검토했다. 결과를 다섯 가지로 정리한다.

첫째, 현황 자료를 보면 이 문제는 이미 일상의 규모에 이르렀다. 한국에서는 44.5%가 생성형 AI를 써 보았고, Deezer에 하루 올라오는 곡의 절반 넘게가 AI 곡이며, 한국과 유럽연합에서는 표시 규칙이 시행되었다.

둘째, 원형처럼 보이는 패턴은 생성형 AI 안에서 실제로 나타나며, 개념상 두 겹으로 나눌 수 있다. 한 겹은 사람 마음의 끌개를 모델이 되풀이한 것이고, 다른 한 겹은 자료의 치우침과 설계 선택에서 비롯했으면서 보편적인 척한다. 지금의 증거로는 두 겹이 겹쳐 있고, 둘을 가를 시험은 아직 모델에 적용되지 않았다.

셋째, 되먹임 고리가 두 겹을 함께 퍼뜨린다. **사람들이 같은 몇 가지 도구를 쓰면 결과물이 비슷해지고, 그 결과물이 다음 자료가 된다**. 글과 말에서 측정된 것은 고리의 앞 절반, 즉 모델이 사람의 말투를 바꾸는 과정이다. 그 결과물이 다음 모델을 좁히는 뒤 절반은 아직 실제 모델에서 재지 못했다.

넷째, 생성형 AI의 등장은 동시 발견처럼 보이지만, 발견자들이 논문과 자료와 사람을 나눠 가졌으므로 그 범주에 넣기 어렵다. 머튼의 틀은 일이 벌어진 뒤에 설명할 수 있을 뿐 미리 예측하지 못한다.

다섯째, 아무것도 바뀌지 않으면 평균 쪽으로 쏠림이 커지고 가장자리는 얇아질 가능성이 크며, 자료에서 비중이 작은 언어와 문화가 가장 먼저 영향을 받는다. 반대쪽으로 밀 수 있는 힘은 선택, 사람이 만든 자료를 지키는 일, 설계다. 어느 쪽으로 갈지는 조건에 달렸고, 힘마다의 근거는 표 5에 정리했다.

이 보고서에는 한계가 있다. 문헌 연구여서 직접 실험하지 않았다. 동질화의 근거는 대부분 특정 모델에 짧은 글쓰기를 시킨 과제에서 나왔으므로, 이미지나 다른 언어, 이후에 나온 모델에서는 결과가 다를 수 있다. 일부 자료는 사전 공개본이고, Sourati 연구진의 글은 측정 없이 논증만 하는 의견 논문이다. Kobak과 Liang의 추정은 낱말 빈도에 기대므로 누가 썼는지는 알지 못한 채 흔적만 잰다.
## 참고문헌

1. Jung, C. G. 「The Archetypes and the Collective Unconscious」. *Collected Works*, vol. 9, part 1. Princeton University Press, 1959.
2. Hegel, G. W. F. *Grundlinien der Philosophie des Rechts*. Berlin, 1820; *Vorlesungen über die Philosophie der Geschichte*. Hg. Eduard Gans. Berlin, 1837.
3. TechCrunch. OpenAI DevDay 보도, 2025.10.6. (ChatGPT 주간 이용자 8억 명, 회사 발표 수치).
4. Pew Research Center. 미국 성인의 ChatGPT 및 AI 챗봇 이용 조사, 2025. 2.~3.과 2026. 2.
5. 과학기술정보통신부. 「2025 인터넷이용실태조사」. 2026.3.31. 발표.
6. Deezer. 일일 업로드 중 AI 생성 곡 비중에 관한 발표, 2025. 1.~2026. 7. Engadget, DJ Mag 보도.
7. Graphite. 새로 올라온 영어 웹 기사 중 AI 작성 비중 분석. Axios 보도, 2026.5.15.
8. Merriam-Webster. 2025 올해의 단어 「slop」. 2025. 12.
9. 대한민국. 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」(2026.1.22. 시행).
10. European Union. Regulation (EU) 2024/1689 (AI Act) 제50조. AI 생성물 투명성 행동강령, 첫 초안 2025.12.17., 최종본 2026.6.10., 집행위원회 적합 의견 2026.7.8.
11. Spotify. 아티스트와 청취자를 위한 AI 보호 조치 발표, 2025.9.25.
12. Bartz v. Anthropic PBC, No. 3:24-cv-05417 (N.D. Cal.), 공정 이용 판단(2025. 6.) 및 합의안 예비 승인 결정(2025.9.25.).
13. Getty Images (US) Inc. v Stability AI Ltd [2025] EWHC 2863 (Ch), 잉글랜드·웨일스 고등법원, 2025.11.4.
14. 법률신문. 「'AI학습에 왜 우리 기사 쓰나' 방송사들 네이버에 소송」. 2025.1.18. lawtimes.co.kr/news/articleViewAmp.html?idxno=204853
15. 뉴스토마토. 「AI시대 저작권 두고 법적 공방…지상파 '뉴스는 저작물' VS. 네이버 '보호 대상 아냐'」. 2025.9.18. newstomato.com/ReadNews.aspx?no=1275381
16. Shumailov, Ilia, et al. 「AI models collapse when trained on recursively generated data」. *Nature* 631, 2024, pp. 755–759.
17. Gerstgrasser, Matthias, et al. 「Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data」. arXiv:2404.01413 사전 공개본, 2024.
18. Hintze, Arend, Frida Proschinger Åström, and Jory Schossau. 「Autonomous language-image generation loops converge to generic visual motifs」. *Patterns*, 2025.12.19. 게재. doi:10.1016/j.patter.2025.101451
19. Bastian, Adolf. *Der Mensch in der Geschichte*. Leipzig: Otto Wigand, 1860.
20. Campbell, Joseph. *The Hero with a Thousand Faces*. Pantheon Books, 1949.
21. Lévi-Strauss, Claude. *Le Cru et le cuit*. Paris: Plon, 1964.
22. Boyer, Pascal. *Religion Explained: The Evolutionary Origins of Religious Thought*. Basic Books, 2001.
23. Barrett, Justin L., and Melanie A. Nyhof. 「Spreading Non-natural Concepts: The Role of Intuitive Conceptual Structures in Memory and Transmission of Cultural Materials」. *Journal of Cognition and Culture* 1(1), 2001, pp. 69–100.
24. Brown, Donald E. *Human Universals*. McGraw-Hill, 1991.
25. Mehr, Samuel A., et al. 「Universality and diversity in human song」. *Science* 366(6468), 2019, eaax0868.
26. Ćwiek, Aleksandra, et al. 「The bouba/kiki effect is robust across cultures and writing systems」. *Philosophical Transactions of the Royal Society B* 377(1841), 2022, 20200390.
27. Jaspers, Karl. *Vom Ursprung und Ziel der Geschichte*. Zürich: Artemis, 1949.
28. Mullins, Daniel Austin, et al. 「A systematic assessment of 'Axial Age' proposals using global comparative historical evidence」. *American Sociological Review* 83(3), 2018, pp. 596–626.
29. Merton, Robert K. 「Singletons and Multiples in Scientific Discovery」. *Proceedings of the American Philosophical Society* 105(5), 1961, pp. 470–486.
30. Ogburn, William F., and Dorothy S. Thomas. 「Are Inventions Inevitable? A Note on Social Evolution」. *Political Science Quarterly* 37(1), 1922, pp. 83–98.
31. Sperber, Dan. *Explaining Culture: A Naturalistic Approach*. Oxford: Blackwell, 1996.
32. Kirby, Simon, Hannah Cornish, and Kenny Smith. 「Cumulative cultural evolution in the laboratory: An experimental approach to the origins of structure in human language」. *PNAS* 105(31), 2008, pp. 10681–10686.
33. Sheldrake, Rupert. *A New Science of Life*. London: Blond & Briggs, 1981.
34. Maddox, John. 「A book for burning?」 *Nature* 293, 1981, p. 245.
35. Huh, Minyoung, Brian Cheung, Tongzhou Wang, and Phillip Isola. 「Position: The Platonic Representation Hypothesis」. *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 2024. arXiv:2405.07987
36. Xu, Weijia, et al. 「Echoes in AI: Quantifying lack of plot diversity in LLM outputs」. *PNAS* 122(35), 2025, e2504966122.
37. Acerbi, Alberto, and Joseph M. Stubbersfield. 「Large language models show human-like content biases in transmission chain experiments」. *PNAS* 120(44), 2023, e2313790120.
38. Perez, Jérémy, et al. 「When LLMs Play the Telephone Game: Cultural Attractors as Conceptual Tools to Evaluate LLMs in Multi-turn Settings」. *ICLR 2025*. arXiv:2407.04503
39. Bianchi, Federico, et al. 「Easily Accessible Text-to-Image Generation Amplifies Demographic Stereotypes at Large Scale」. *FAccT '23*, 2023, pp. 1493–1504. doi:10.1145/3593013.3594095
40. Atari, Mohammad, Mona J. Xue, Peter S. Park, Damián E. Blasi, and Joseph Henrich. 「Which Humans?」 PsyArXiv 사전 공개본, 2023.
41. Henrich, Joseph, Steven J. Heine, and Ara Norenzayan. 「The weirdest people in the world?」 *Behavioral and Brain Sciences* 33(2–3), 2010, pp. 61–83.
42. Bender, Emily M., Timnit Gebru, Angelina McMillan-Major, and Shmargaret Shmitchell. 「On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?」 *FAccT '21*, 2021, pp. 610–623.
43. Doshi, Anil R., and Oliver P. Hauser. 「Generative AI enhances individual creativity but reduces the collective diversity of novel content」. *Science Advances* 10(28), 2024, eadn5290.
44. Padmakumar, Vishakh, and He He. 「Does Writing with Language Models Reduce Content Diversity?」 *ICLR 2024*. arXiv:2309.05196
45. Kirk, Robert, et al. 「Understanding the Effects of RLHF on LLM Generalisation and Diversity」. *ICLR 2024*. arXiv:2310.06452
46. Agarwal, Dhruv, Mor Naaman, and Aditya Vashistha. 「AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances」. *CHI '25*, 2025. doi:10.1145/3706598.3713564
47. Jiang, Liwei, et al. 「Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond)」. *NeurIPS 2025*, Datasets and Benchmarks Track. arXiv:2510.22954
48. Kobak, Dmitry, et al. 「Delving into LLM-assisted writing in biomedical publications through excess vocabulary」. *Science Advances*, 2025, eadt3813. doi:10.1126/sciadv.adt3813
49. Liang, Weixin, et al. 「Quantifying large language model usage in scientific papers」. *Nature Human Behaviour*, 2025. doi:10.1038/s41562-025-02273-8
50. Yakura, Hiromu, et al. 「Empirical evidence of Large Language Model's influence on human spoken communication」. arXiv:2409.01754, 2024 사전 공개본.
51. Chaney, Allison J. B., Brandon M. Stewart, and Barbara E. Engelhardt. 「How Algorithmic Confounding in Recommendation Systems Increases Homogeneity and Decreases Utility」. *RecSys '18*, 2018. doi:10.1145/3240323.3240370
52. Anderson, Ashton, Lucas Maystre, Ian Anderson, Rishabh Mehrotra, and Mounia Lalmas. 「Algorithmic Effects on the Diversity of Consumption on Spotify」. *WWW '20*, 2020, pp. 2155–2165. doi:10.1145/3366423.3380281
53. Bommasani, Rishi, Kathleen A. Creel, Ananya Kumar, Dan Jurafsky, and Percy Liang. 「Picking on the Same Person: Does Algorithmic Monoculture lead to Outcome Homogenization?」 *NeurIPS 2022*. arXiv:2211.13972
54. Sourati, Zhivar, Alireza S. Ziabari, and Morteza Dehghani. 「The Homogenizing Effect of Large Language Models on Human Expression and Thought」. arXiv:2508.01491, 2025 (의견 논문, *Trends in Cognitive Sciences*, 2026).
55. Sohl-Dickstein, Jascha, et al. 「Deep Unsupervised Learning using Nonequilibrium Thermodynamics」. *ICML 2015*, PMLR 37, 2015, pp. 2256–2265.
56. Song, Yang, and Stefano Ermon. 「Generative Modeling by Estimating Gradients of the Data Distribution」. *Advances in Neural Information Processing Systems* 32, 2019.
57. Ho, Jonathan, Ajay Jain, and Pieter Abbeel. 「Denoising Diffusion Probabilistic Models」. *Advances in Neural Information Processing Systems* 33, 2020, pp. 6840–6851.
58. Song, Yang, et al. 「Score-Based Generative Modeling through Stochastic Differential Equations」. *ICLR 2021*. arXiv:2011.13456
59. Rombach, Robin, et al. 「High-Resolution Image Synthesis with Latent Diffusion Models」. *CVPR 2022*. arXiv:2112.10752
60. Ramesh, Aditya, et al. 「Hierarchical Text-Conditional Image Generation with CLIP Latents」. arXiv:2204.06125, 2022.
61. Saharia, Chitwan, et al. 「Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding」. arXiv:2205.11487, 2022.
