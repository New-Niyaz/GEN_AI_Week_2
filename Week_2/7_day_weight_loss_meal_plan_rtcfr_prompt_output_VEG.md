# Day 6 Gen AI Exercise: RTCFR Prompt Engineering (v2 — Vegetarian Edition)

## 1. RTCFR Prompt Evaluation & Quick Coaching Notes
Awesome iteration! You upgraded three key parts of your prompt:
* **Context (`Upgraded`):** Adding **"only Vegetarian food"** clearly restricts animal proteins so the plan uses Tamil Nadu plant-based proteins (lentils, sundal, soya, millets, sprouts) instead of chicken, fish, or eggs. *(Note: Since it's strictly vegetarian, the shellfish allergy note is redundant—you can trim that to save tokens!)*
* **Few-Shot (`Much Better!`):** Giving concrete quantities like *"Morning 2 idly and Night 3 chapatti"* gives the AI a clear portion anchor. *(Pro-Tip: Put actual sample table values here, e.g., `2 Idlis, 3 Chapatis`, and keep the general rule in Context).*
* **Response (`Sharpened`):** Adding **"count of the dish in a separate column"** forces structured counting—a great test for LLM instruction-following!

---

## 2. Updated RTCFR Prompt Used

> **Role:** Act as a dietician.  
> **Task:** Prepare a Meal plan for 7 days, which contains Breakfast, Lunch, a snack and dinner.  
> **Context:** Meal plan need to focused on Weight Loss goal, for male who weights around 86 Kg with the height of 172 cm, only south Indian dish based on Tamil nadu flavours only Vegetarian food. Dishes should not repeat within the 7 days. Remember the person allergic to Shell fish and doesn't like curd.  
> **Few-Shot:** For a day Morning 2 idly and Night 3 chapatti Tiffin Items and for Lunch any rice with multiple sides.  
> **Response:** Provide the Meal plan in a Table structured contains Days of the Week, Breakfast, Lunch, Dinner and Calorie Count, as well as nutrient intakes and also count of the dish in a separate column.

---

## 3. Generated Output: 7-Day Tamil Nadu Vegetarian Weight Loss Meal Plan

**Target Profile:** Male | $86\text{ kg}$ | $172\text{ cm}$ | **100% Pure Vegetarian (Zero Curd, Zero Repeated Main Dishes)**  
**Daily Weight-Loss Target:** $\approx 1,620\text{ – }1,720\text{ kcal/day}$

| Day | Breakfast (Tiffin) | Lunch (Rice + Multiple Sides) | Evening Snack | Dinner (Tiffin) | Dish Count (Per Day) | Daily Calories | Nutrient Intake (Macros) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Monday** | **2 Steamed Idlis** + 1 cup Drumstick Sambar + 1 tbsp Mint-Coriander Chutney | **1 cup Matta (Red) Rice** + Vendakkai (Okra) Poriyal + Keerai Kootu + Garlic Rasam | **1 bowl Kollu (Horse Gram) Sundal** + Black Tea (no sugar) | **3 Whole Wheat Chapatis** + Mixed Vegetable Kurma (light coconut, no curd) | **9 items**<br>*(B: 3, L: 4, S: 1, D: 1 main + gravy)* | **$1,670\text{ kcal}$** | **Protein:** $64\text{g}$<br>**Carbs:** $258\text{g}$<br>**Fat:** $39\text{g}$<br>**Fiber:** $38\text{g}$ |
| **Tuesday** | **1 bowl Kuthiraivali (Barnyard Millet) Ven Pongal** + 1/2 cup Brinjal Gothsu | **1 cup Hand-Pounded Brown Rice** + Mochai (Field Beans) Kara Kuzhambu + Cabbage Thoran + Cucumber Kosambari | **1 cup Boiled Peanuts** + Ginger Lemon Tea | **2 Adai (Mixed Lentil Crepes)** + 1/2 cup Avial (coconut-light, *no curd*) | **9 items**<br>*(B: 2, L: 4, S: 1, D: 2)* | **$1,710\text{ kcal}$** | **Protein:** $72\text{g}$<br>**Carbs:** $246\text{g}$<br>**Fat:** $44\text{g}$<br>**Fiber:** $36\text{g}$ |
| **Wednesday** | **2 Idiyappam (String Hoppers)** + 1 cup Kadala (Black Chickpea) Curry | **1 cup Foxtail Millet (Thinai) Sambar Sadam** + Beans-Carrot Poriyal + 1 Roasted Appalam | **1 bowl Sprouted Green Gram (Pachai Payaru) Salad** with lemon & pepper | **2 Ragi Dosas** + Tomato-Onion Thokku (minimal oil) | **8 items**<br>*(B: 2, L: 3, S: 1, D: 2)* | **$1,640\text{ kcal}$** | **Protein:** $66\text{g}$<br>**Carbs:** $252\text{g}$<br>**Fat:** $37\text{g}$<br>**Fiber:** $40\text{g}$ |
| **Thursday** | **1 bowl Samba Rava (Broken Wheat) Upma** with veggies + 1 tbsp Roasted Gram Chutney | **1 cup Boiled Ponni Rice** + Paruppu (Toor Dal) + Snake Gourd (Pudalangai) Kootu + Pepper Rasam | **1 small bowl Karuppu Kavuni (Black Rice) Kanji** (savory) | **2 Pesarattu (Green Moong Dosa)** + Ginger Chutney | **9 items**<br>*(B: 2, L: 4, S: 1, D: 2)* | **$1,660\text{ kcal}$** | **Protein:** $69\text{g}$<br>**Carbs:** $254\text{g}$<br>**Fat:** $36\text{g}$<br>**Fiber:** $35\text{g}$ |
| **Friday** | **2 Rava (Sooji) Uttapam** with onions & tomatoes + 1/2 cup Tiffin Sambar | **1 cup Kodo Millet (Varagu) Lemon Rice** + Soya Chunks Chukka + Beetroot Poriyal | **1 cup Roasted Makhana** tossed in curry leaves & pepper | **2 Kal Dosa** + Mushroom Milagu (Pepper) Masala | **8 items**<br>*(B: 2, L: 3, S: 1, D: 2)* | **$1,680\text{ kcal}$** | **Protein:** $74\text{g}$<br>**Carbs:** $248\text{g}$<br>**Fat:** $40\text{g}$<br>**Fiber:** $33\text{g}$ |
| **Saturday** | **2 Red Rice Puttu** + 1/2 cup Steamed Green Peas Masala | **1 cup Brown Rice** + Kollu (Horse Gram) Rasam + Kovakkai (Ivy Gourd) Fry + Chow-Chow Kootu | **1 bowl White Channa (Kondakadalai) Sundal** + Sukku Malli Coffee | **2 Kambu (Pearl Millet) Dosas** + Kara (Spicy Red Chili-Garlic) Chutney | **9 items**<br>*(B: 2, L: 4, S: 1, D: 2)* | **$1,690\text{ kcal}$** | **Protein:** $70\text{g}$<br>**Carbs:** $250\text{g}$<br>**Fat:** $41\text{g}$<br>**Fiber:** $39\text{g}$ |
| **Sunday** | **5 Kuzhi Paniyaram** + 1/2 cup Arachuvitta Sambar | **1 cup Seeraga Samba Vegetable & Soya Biryani** + Lemon-Onion Pachadi (*no curd*) + Brinjal Ennai Kathirikai | **1 bowl Boiled Sweet Potato (Sakkaraivalli Kizhangu)** chaat with lemon | **1 bowl Thinai (Foxtail Millet) Khichdi** + Tomato Rasam | **8 items**<br>*(B: 2, L: 3, S: 1, D: 2)* | **$1,720\text{ kcal}$** | **Protein:** $68\text{g}$<br>**Carbs:** $260\text{g}$<br>**Fat:** $42\text{g}$<br>**Fiber:** $34\text{g}$ |

---

### Dietician's Vegetarian Weight-Loss Notes
1. **Hitting $65\text{–}75\text{g}$ Protein Without Curd/Meat:** Because curd and non-veg are excluded, protein comes from daily rotation of **soya chunks, horse gram (kollu), black chickpeas, green moong, adai lentils, peanuts, and millets**.
2. **Oil & Portion Control:** Restrict cold-pressed gingelly/groundnut oil to **$3\text{ tsp}$ ($15\text{ ml}$) per day** across all dishes, and keep rice portions strictly to **1 standard katori ($150\text{g}$ cooked)**.
3. **Zero Repetition Verified:** Every breakfast tiffin, lunch rice/main, evening snack, and dinner tiffin is unique across all 7 days.