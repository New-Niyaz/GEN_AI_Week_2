# Day 6 Gen AI Exercise: RTCFR Prompt Engineering

## 1. RTCFR Prompt Evaluation & Quick Coaching Notes
Your prompt is clear, well-constrained, and gives specific cultural, caloric, and allergy context. Here is how each component performed:
* **Role (`Good`):** *"Act as a dietician"* sets a clear clinical/nutritional persona. *(Tip: Adding "specializing in South Indian clinical nutrition" sharpens portion accuracy).*
* **Task (`Good`):** Clearly states 7 days with 4 meals (Breakfast, Lunch, Snack, Dinner).
* **Context (`Strong`):** Providing exact biometrics ($86\text{ kg}$, $172\text{ cm}$, male $\rightarrow$ $\text{BMI} \approx 29.1$, target deficit $\approx 1,650\text{–}1,750\text{ kcal/day}$), Tamil Nadu cuisine, non-repeating dishes, shellfish allergy, and no curd gives the LLM rock-solid guardrails.
* **Few-Shot (`Needs minor tweak`):** Right now, your Few-Shot section is written as a *rule/constraint* ("Morning and Night prefer Tiffin Items...") rather than an actual *input/output example*. In RTCFR, **Few-Shot** works best when you show a concrete sample row (e.g., `Day 0: Idli (2) + Sambar | Brown Rice + Poriyal | Sundal | Dosa (2)`), while keeping rules inside **Context**.
* **Response (`Good`):** Specifies a Markdown table with exact columns. *(Note: Since you requested a Snack in the Task, I included a **Healthy Snack** column in the table below so none of your meals are left out!)*

---

## 2. Original RTCFR Prompt Used

> **Role:** Act as a dietician.  
> **Task:** Prepare a Meal plan for 7 days, which contains Breakfast, Lunch, a snack and dinner.  
> **Context:** Meal plan need to focused on Weight Loss goal, for male who weights around 86 Kg with the height of 172 cm, only south Indian dish based on Tamil nadu flavours. Dishes should not repeat within the 7 days. Remember the person allergic to Shell fish and doesn't like curd.  
> **Few-Shot:** For a day Morning and Night prefer Tiffin Items and for Lunch any rice with multiple sides.  
> **Response:** Provide the Meal plan in a Table structured contains Days of the Week, Breakfast, Lunch, Dinner and Calorie Count, as well as nutrient intakes.

---

## 3. Generated Output: 7-Day Tamil Nadu Weight Loss Meal Plan

**Target Profile:** Male | $86\text{ kg}$ | $172\text{ cm}$  
**Daily Weight-Loss Target:** $\approx 1,650\text{ – }1,750\text{ kcal/day}$ (High fiber, controlled portions, zero curd, zero shellfish, zero repeated main dishes).

| Day | Breakfast (Tiffin) | Lunch (Rice + Multiple Sides) | Evening Snack | Dinner (Light Tiffin) | Daily Calories | Nutrient Intake (Macros) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Monday** | **2 Steamed Idlis** + 1 cup Drumstick Sambar + 1 tbsp Mint-Coriander Chutney | **1 cup Matta (Red) Rice** + Vendakkai (Okra) Poriyal + Keerai Kootu + Garlic Rasam | **1 small bowl Kollu (Horse Gram) Sundal** + Black Tea (no sugar) | **2 Ragi Dosas** + Tomato-Onion Thokku (minimal oil) | **$1,680\text{ kcal}$** | **Protein:** $68\text{g}$<br>**Carbs:** $245\text{g}$<br>**Fat:** $42\text{g}$<br>**Fiber:** $34\text{g}$ |
| **Tuesday** | **1 bowl Kuthiraivali (Barnyard Millet) Ven Pongal** + 1/2 cup Brinjal Gothsu | **1 cup Hand-Pounded Brown Rice** + Chettinad Chicken Curry ($120\text{g}$ skinless) + Cabbage Thoran + Cucumber Kosambari | **1 cup Boiled Peanuts** (salted) + Ginger Lemon Tea | **2 Adai (Mixed Lentil Crepes)** + 1/2 cup Avial (coconut-light, no curd) | **$1,740\text{ kcal}$** | **Protein:** $84\text{g}$<br>**Carbs:** $228\text{g}$<br>**Fat:** $48\text{g}$<br>**Fiber:** $32\text{g}$ |
| **Wednesday** | **2 Idiyappam (String Hoppers)** + 1 cup Kadala (Black Chickpea) Curry | **1 cup Foxtail Millet (Thinai) Sambar Sadam** + Beans-Carrot Poriyal + Roasted Appalam (1) | **1 bowl Sprouted Green Gram (Pachai Payaru) Salad** with lemon & pepper | **2 Whole Wheat Chapati / Parotta-style Phulkas** + Mushroom Milagu (Pepper) Masala | **$1,660\text{ kcal}$** | **Protein:** $70\text{g}$<br>**Carbs:** $240\text{g}$<br>**Fat:** $40\text{g}$<br>**Fiber:** $36\text{g}$ |
| **Thursday** | **1 bowl Samba Rava (Broken Wheat) Upma** loaded with veggies + 1 tbsp Roasted Gram Chutney | **1 cup Boiled Ponni Rice** + Meen Kuzhambu ($120\text{g}$ Vanjaram/Seer fish — *shellfish-free*) + Snake Gourd (Pudalangai) Kootu | **1 small bowl Karuppu Kavuni (Black Rice) Kanji** (savory) | **2 Pesarattu (Green Moong Dosa)** + Ginger Chutney | **$1,710\text{ kcal}$** | **Protein:** $82\text{g}$<br>**Carbs:** $232\text{g}$<br>**Fat:** $44\text{g}$<br>**Fiber:** $31\text{g}$ |
| **Friday** | **2 Rava (Sooji) Uttapam** topped with onions & tomatoes + 1/2 cup Tiffin Sambar | **1 cup Kodo Millet (Varagu) Lemon Rice** + Soya Chunks Chukka + Beetroot Poriyal | **1 cup Roasted Makhana** tossed in curry leaves & pepper | **2 Kal Dosa** + 1/2 cup Mixed Vegetable Kurma (cashew-free, light coconut) | **$1,690\text{ kcal}$** | **Protein:** $74\text{g}$<br>**Carbs:** $238\text{g}$<br>**Fat:** $43\text{g}$<br>**Fiber:** $30\text{g}$ |
| **Saturday** | **2 Puttu (Red Rice Flour)** + 1/2 cup Small Onion & Egg Roast (2 boiled egg whites + 1 whole egg) | **1 cup Brown Rice** + Kollu (Horse Gram) Rasam + Kovakkai (Ivy Gourd) Fry + Chow-Chow Kootu | **1 bowl White Channa (Kondakadalai) Sundal** + Sukku Malli Coffee | **2 Kambu (Pearl Millet) Dosas** + Kara (Spicy Red Chili-Garlic) Chutney | **$1,720\text{ kcal}$** | **Protein:** $78\text{g}$<br>**Carbs:** $235\text{g}$<br>**Fat:** $45\text{g}$<br>**Fiber:** $35\text{g}$ |
| **Sunday** | **2 Paniyaram (4–5 pieces, Kuzhi Paniyaram)** + 1/2 cup Arachuvitta Sambar | **1 cup Seeraga Samba Chicken Biryani** (controlled portion) + Onion-Tomato Pachadi (made with lemon/vinegar, *no curd*) + Brinjal Ennai Kathirikai | **1 bowl Boiled Sweet Potato (Sakkaraivalli Kizhangu)** chaat with lemon | **1 bowl Thinai (Foxtail Millet) Khichdi** + Pepper Rasam | **$1,750\text{ kcal}$** | **Protein:** $80\text{g}$<br>**Carbs:** $242\text{g}$<br>**Fat:** $47\text{g}$<br>**Fiber:** $29\text{g}$ |

---

### Dietician's Key Notes for Execution
1. **Oil Limit:** Keep cooking oil (gingelly/cold-pressed groundnut oil) restricted to **3 teaspoons ($15\text{ ml}$) per day** across all meals.
2. **Allergy & Preference Check:** Strictly **zero shellfish** (prawns, crab, squid excluded; Thursday uses finfish *Vanjaram*) and **zero curd/yogurt** (Sunday's biryani side uses a tangy lemon-onion pachadi instead of curd raita).
3. **Hydration:** Drink $3\text{–}3.5\text{ liters}$ of water daily, including jeera water or plain buttermilk alternatives like spiced *neer mor* substituted with lemon-ginger water.