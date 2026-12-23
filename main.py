from flask import Flask, render_template, request, jsonify, redirect, url_for
import os
import cv2
import traceback
from model import get_prediction
#from engine.model2 import get_prediction1
import joblib
import numpy as np


import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import string
from datetime import datetime

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('home.html')

@app.route('/pneumonia')
def pneumonia():
    return render_template('pnumenia.html')

@app.route('/heart_disease')
def heart_disease():
    return render_template('heart.html')

@app.route('/medical_chat')
def medical_chat():
    return render_template('chat.html')
 @app.route('E:\vitalysis\Project with heart')
 def cancer_disease():
 return render_template('cancer.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if 'file' not in request.files:
            return jsonify({'result': 'No file part'}), 400

        file = request.files['file']

        if file.filename == '':
            return jsonify({'result': 'No selected file'}), 400

        upload_folder = 'uploads'
        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)

        file_path = os.path.join(upload_folder, file.filename)
        file.save(file_path)

        class_name = get_prediction(file_path)
        return jsonify({'result': class_name}), 200
    
    except Exception as e:
        error_message = traceback.format_exc()
        print(error_message)
        print(e)
        
        return jsonify({'result': f"error in server! {str(e)}"}), 500



model = joblib.load('assets\heart-disease_100%.h5')
# Define route for prediction
@app.route('/predict2', methods=['POST'])
def predict2():
    # Get form data
    data = request.form.to_dict()

    # Convert form data to numpy array for prediction
    features = np.array(list(data.values()), dtype=float)

    # Make prediction
    prediction = model.predict([features])[0]

    # Return prediction result
    return jsonify({'prediction': int(prediction)})
##################################################



# Initialize NLTK resources


# Initialize stopwords and lemmatizer
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

# Medical database mapping symptoms to potential diagnoses

symptom_database = {
    "hi": "hi can i help you.?",
    "headache": "You might have a migraine. Get some rest and consult a doctor if it persists.",
    "fever": "You may have a viral infection. Drink plenty of fluids and rest.",
    "cough": "It could be a sign of a cold or flu. If persistent, consult a doctor.",
    "fatigue": "You may be experiencing fatigue due to various reasons such as lack of sleep, stress, or an underlying medical condition. Try getting enough rest and consider consulting a doctor if it persists.",
    "pharyngitis": "A pharyngitis or sore throat can be caused by viral or bacterial infections. Gargle with warm salt water and rest your voice. If it persists or is accompanied by other symptoms, see a doctor.",
    "stomachache": "Stomachache can be caused by various factors including indigestion, gastritis, or gastroenteritis. Avoid spicy or heavy foods, drink plenty of fluids, and consider over-the-counter remedies. If severe or persistent, consult a doctor.",
    "myalgia": "myalgia or Muscle pain can result from overexertion, injury, or underlying conditions like fibromyalgia. Rest the affected muscles, apply ice or heat, and consider over-the-counter pain relievers. If it persists or is severe, consult a doctor.",
    "breathlessness": "Breathlessness can be a sign of various conditions including asthma, pneumonia, or heart problems. If experiencing sudden or severe breathlessness, seek medical attention immediately.",
    "rhinorrhea": "A rhinorrhea or runny nose is commonly caused by viral infections like the common cold or allergies. Use over-the-counter remedies to alleviate symptoms and rest. If persistent or accompanied by other symptoms, consult a doctor.",
    "diarrhea": "Diarrhea can be caused by infections, food poisoning, or underlying conditions like irritable bowel syndrome. Stay hydrated by drinking plenty of fluids and consider over-the-counter medications to manage symptoms. If severe or persistent, consult a doctor.",
    "vomiting": "Vomiting can be caused by infections, food poisoning, or gastrointestinal conditions. Stay hydrated by sipping water or electrolyte solutions and avoid solid foods until vomiting subsides. If unable to keep fluids down or if vomiting persists, seek medical attention.",
    "arthralgia": "Joint pain can result from conditions like arthritis, injury, or autoimmune diseases. Rest the affected joint, apply ice or heat, and consider over-the-counter pain relievers. If persistent or severe, consult a doctor for proper diagnosis and treatment.",
    "rash": "A rash can be caused by allergic reactions, infections, or underlying skin conditions. Keep the affected area clean and dry, and avoid scratching to prevent further irritation. If accompanied by fever or other concerning symptoms, consult a doctor.",
    "dizziness": "Dizziness can result from various factors including inner ear problems, dehydration, or low blood pressure. Sit or lie down if feeling dizzy and drink water. If accompanied by severe headaches or loss of consciousness, seek medical attention.",
    "pectoralgia": "pectoralgia or Chest pain can be a symptom of heart problems such as angina or a heart attack. Seek immediate medical attention if experiencing sudden or severe chest pain, especially if accompanied by shortness of breath, nausea, or sweating.",
    "swelling": "Swelling can occur due to injuries, infections, or underlying conditions such as edema or arthritis. Elevate the affected area, apply ice, and rest. If swelling is severe or persists, consult a doctor.",
    "dysphagia": "Difficulty swallowing, also known as dysphagia, can result from conditions like gastroesophageal reflux disease (GERD), throat infections, or neurological disorders. Avoid foods that are difficult to swallow and consult a doctor if persistent.",
    "diplopia": "diplopia or Changes in vision, such as blurriness or double vision, can indicate eye problems or underlying health conditions like diabetes or hypertension. If experiencing sudden or severe vision changes, seek immediate medical attention.",
    "numbness": "Numbness sensations can be caused by nerve compression, vitamin deficiencies, or underlying conditions like multiple sclerosis. If persistent or spreading, consult a doctor for evaluation and treatment.",
    "distractibility": "distractibility or Concentration difficulty can result from stress, anxiety, sleep disorders, or underlying medical conditions like attention deficit hyperactivity disorder (ADHD). Practice relaxation techniques and maintain a healthy lifestyle. If persistent, consult a doctor for evaluation.",
    "amnesia": "amnesia or Memory loss can occur due to aging, stress, sleep deprivation, or underlying conditions like Alzheimer's disease. Practice memory exercises and maintain a healthy lifestyle. If memory problems interfere with daily functioning, consult a doctor for evaluation.",
    "emaciation": "emaciation or Unintentional weight loss can be a sign of underlying medical conditions such as hyperthyroidism, diabetes, or cancer. Keep track of your weight changes and consult a doctor if experiencing significant or unexplained weight loss.",
    "obesity": "obesity or Unexplained weight gain can result from hormonal imbalances, medications, or underlying conditions like hypothyroidism or polycystic ovary syndrome (PCOS). Maintain a balanced diet and exercise regularly. If experiencing rapid or significant weight gain, consult a doctor.",
    "oligomenorrhea": "oligomenorrhea or Irregular menstrual cycles can be caused by hormonal imbalances, stress, weight changes, or underlying conditions like polycystic ovary syndrome (PCOS) or thyroid disorders. Keep track of your menstrual cycles and consult a doctor if irregularities persist.",
    "hyposexuality": "hyposexuality, or Decreased libido, or low sex drive, can result from stress, hormonal imbalances, relationship issues, or underlying medical conditions like depression or low testosterone levels. Maintain open communication with your partner and consult a doctor if libido changes persist.",
    "constipation": "Constipation can be caused by dietary factors, dehydration, lack of physical activity, or underlying conditions like irritable bowel syndrome (IBS) or thyroid disorders. Increase fiber intake, stay hydrated, and consider over-the-counter remedies. If persistent, consult a doctor.",
    "diuresis": "diuresis or Frequent urination can be a sign of urinary tract infections, diabetes, or prostate problems (in men). Drink plenty of water and avoid caffeine and alcohol. If frequent urination is accompanied by pain or discomfort, consult a doctor.",
    "increased thirst": "Increased thirst can be a symptom of dehydration, diabetes, or certain medications. Drink plenty of water throughout the day and avoid sugary beverages. If excessive thirst persists, consult a doctor for evaluation.",
    "alopecia": "alopecia or Hair loss can result from hormonal changes, genetics, medications, or underlying conditions like thyroid disorders or autoimmune diseases. Maintain a healthy diet and avoid harsh hair treatments. If experiencing sudden or severe hair loss, consult a doctor.",
    "diaphoresis": "diaphoresis or Night sweats can be caused by hormonal imbalances, infections, or underlying conditions like menopause or cancer. Keep your bedroom cool and comfortable, and practice relaxation techniques. If night sweats are severe or persistent, consult a doctor.",
    "insomnia": "Difficulty sleeping, also known as insomnia, can result from stress, anxiety, depression, or underlying medical conditions like sleep apnea or restless legs syndrome. Practice good sleep hygiene and consider relaxation techniques. If insomnia persists, consult a doctor.",
    "snoring": "Snoring can be a sign of sleep apnea, obesity, or nasal congestion. Maintain a healthy weight, sleep on your side, and avoid alcohol before bedtime. If snoring is loud or accompanied by other symptoms like gasping for air during sleep, consult a doctor.",
    "Anorexia": "Anorexia or Loss of appetite can result from stress, depression, medications, or underlying medical conditions like digestive disorders or cancer. Eat small, frequent meals and try to include nutritious foods. If loss of appetite persists, consult a doctor.",
    "Hyperphagia": "Hyperphagia or Increased appetite can be a sign of hormonal imbalances, certain medications, or underlying conditions like diabetes or hyperthyroidism. Maintain a balanced diet and avoid excessive calorie intake. If appetite changes are sudden or extreme, consult a doctor.",
    "Hyperhidrosis": "Excessive sweating, also known as hyperhidrosis, can be caused by hormonal imbalances, medications, or underlying conditions like thyroid disorders or diabetes. Wear breathable clothing and use antiperspirants. If excessive sweating affects daily activities, consult a doctor.",
    "Distension": "Distension or Abdominal bloating can result from digestive issues, hormonal changes, or underlying conditions like irritable bowel syndrome (IBS) or ovarian cysts. Avoid gas-producing foods and beverages, and consider over-the-counter remedies. If bloating is severe or persistent, consult a doctor.",
    "Hypothermia": "Hypothermia or Feeling cold can be a sign of anemia, hypothyroidism, or poor circulation. Dress warmly, maintain a comfortable room temperature, and stay active. If feeling cold persists despite these measures, consult a doctor for evaluation.",
    "Hyperthermia": "Feeling hot can be a sign of fever, hormonal changes (such as menopause), or hyperthyroidism. Dress lightly, stay hydrated, and avoid spicy foods. If feeling hot is accompanied by other symptoms like sweating or chills, consult a doctor.",
    "Xerosis": "Xerosis or Dry skin can result from environmental factors, aging, or underlying conditions like eczema or hypothyroidism. Use moisturizers regularly, avoid hot showers, and stay hydrated. If dry skin is severe or persistent, consult a dermatologist.",
    "Onychorrhexis": "Onychorrhexis or Brittle nails can result from nutritional deficiencies, frequent exposure to water or chemicals, or underlying conditions like thyroid disorders or psoriasis. Keep nails trimmed and moisturized, and wear gloves when using harsh chemicals. If brittle nails persist, consult a doctor.",
    "toothache": "Toothache can be caused by tooth decay, gum disease, or dental infections. Rinse your mouth with warm salt water, use over-the-counter pain relievers, and avoid hard or cold foods. If toothache persists or is severe, consult a dentist.",
    "Halitosis": "Bad breath, also known as halitosis, can result from poor oral hygiene, gum disease, or underlying conditions like sinus infections or digestive disorders. Brush and floss regularly, use mouthwash, and stay hydrated. If bad breath persists, consult a dentist or doctor.",
    "Dysarthria": "Dysarthria or Speech difficulty can result from neurological disorders, vocal cord problems, or psychological factors like anxiety. Practice relaxation techniques, stay hydrated, and avoid smoking. If difficulty speaking persists or worsens, consult a doctor for evaluation.",
    "Xerostomia": "Dry mouth can result from medications, dehydration, or underlying conditions like diabetes or Sjögren's syndrome. Stay hydrated by drinking water throughout the day and consider using sugar-free gum or lozenges. If dry mouth persists, consult a doctor.",
    "hoarseness": "hoarseness or Hoarseness can be caused by vocal strain, infections, or underlying conditions like acid reflux or thyroid disorders. Rest your voice, drink plenty of water, and avoid irritants like smoking. If hoarseness persists for more than two weeks, consult a doctor.",
    "Dyspnea": "Dyspnea or Breathing difficulty can be a sign of asthma, allergies, pneumonia, or heart problems. Sit upright, practice deep breathing exercises, and seek medical attention immediately if experiencing severe difficulty breathing or wheezing.",
    "Tachycardia": "Tachycardia or rapid heartbeat or Rapid heartbeat, also known as palpitations, can be a sign of anxiety, dehydration, or underlying heart conditions like arrhythmias or heart failure. Practice relaxation techniques, stay hydrated, and avoid stimulants like caffeine. If palpitations persist or are accompanied by other symptoms like chest pain or fainting, seek medical attention.",
    "Lymphadenopathy": "Lymphadenopathy or Swollen lymph nodes can be a sign of infection, inflammation, or underlying conditions like lymphoma or autoimmune diseases. Apply warm compresses to the swollen area and rest. If swollen lymph nodes persist or are accompanied by other symptoms like fever or weight loss, consult a doctor.",
    "Ataxia": "Ataxia or Balance loss can result from inner ear problems, neurological disorders, or medications. Avoid sudden movements and use handrails or walking aids for support. If balance loss is sudden or severe, seek medical attention immediately.",
    "cephalalgia": "cephalalgia or Frequent headaches can be caused by tension, stress, eye strain, or underlying conditions like migraines or sinus infections. Practice relaxation techniques, maintain good posture, and stay hydrated. If frequent headaches persist or worsen, consult a doctor.",
    "Dorsalgia": "Dorsalgia or Back pain can result from muscle strain, injury, poor posture, or underlying conditions like arthritis or herniated discs. Use proper lifting techniques, maintain good posture, and consider over-the-counter pain relievers. If back pain persists or is severe, consult a doctor.",
    "Amblyopia": "Amblyopia or Blurred vision can be caused by eye strain, dry eyes, or underlying conditions like diabetes or glaucoma. Rest your eyes, use lubricating eye drops, and avoid staring at screens for extended periods. If blurred vision persists or worsens, consult an eye doctor.",
    "Photophobia": "Light sensitivity, or photophobia, can result from eye problems like corneal abrasions, migraines, or underlying conditions like meningitis or uveitis. Wear sunglasses outdoors and dim lights indoors. If sensitivity to light is severe or persistent, consult an eye doctor.",
    "Ageusia": "Ageusia can be caused by viral infections like the common cold, nasal congestion, or underlying conditions like sinusitis or neurological disorders. Practice good nasal hygiene and consult a doctor if smell or taste loss persists or worsens.",
    "Polydipsia": "Polydipsia or Excessive thirst can be a symptom of dehydration, diabetes, or certain medications. Drink plenty of water throughout the day and avoid sugary beverages. If excessive thirst persists, consult a doctor for evaluation.",
    "jaundice": "Skin or eye yellowing, also known as jaundice, can be a sign of liver problems such as hepatitis or gallstones. Seek medical attention immediately if experiencing jaundice, especially if accompanied by abdominal pain or dark urine.",
    "Abdominalgia": "Abdominalgia or Abdominal pain can be caused by digestive issues, menstrual cramps, or underlying conditions like appendicitis or gallstones. Rest, apply heat, and consider over-the-counter pain relievers. If abdominal pain is severe or persistent, consult a doctor.",
    "Dyspnea": "Dyspnea or Difficulty breathing can be a sign of asthma, allergies, pneumonia, or heart problems. Sit upright, practice deep breathing exercises, and seek medical attention immediately if experiencing severe difficulty breathing or wheezing.",
    "bleeding": "Bleeding can result from injuries, cuts, or underlying conditions like hemorrhoids or bleeding disorders. Apply direct pressure to the bleeding area, elevate if possible, and seek medical attention if bleeding is severe or persistent.",
    "Amnesia": "Amnesia or Memory loss can occur due to aging, stress, sleep deprivation, or underlying conditions like Alzheimer's disease. Practice memory exercises and maintain a healthy lifestyle. If memory problems interfere with daily functioning, consult a doctor for evaluation.",
    "numbness": "Numbness sensations can be caused by nerve compression, vitamin deficiencies, or underlying conditions like multiple sclerosis. If persistent or spreading, consult a doctor for evaluation and treatment.",
    "tremors": "Tremors can result from anxiety, stress, caffeine consumption, or underlying conditions like Parkinson's disease or essential tremor. Practice relaxation techniques and avoid stimulants like caffeine. If tremors interfere with daily activities, consult a doctor for evaluation and management.",
    "Arthritis": "Arthritis or Swollen joints can be a sign of arthritis, injury, or underlying conditions like gout or rheumatoid arthritis. Rest the affected joint, apply ice or heat, and consider over-the-counter pain relievers. If swollen joints persist or worsen, consult a doctor for evaluation and treatment.",
    "Ataxia": "Ataxia Difficulty walking can result from injuries, neurological disorders, or underlying conditions like arthritis or multiple sclerosis. Use assistive devices if necessary and seek medical attention if difficulty walking persists or worsens.",
    "Myasthenia": "Myasthenia or Muscle weakness can result from overexertion, nerve damage, or underlying conditions like muscular dystrophy or multiple sclerosis. Rest the affected muscles, apply ice or heat, and consider physical therapy. If muscle weakness is severe or persistent, consult a doctor for evaluation.",
    "seizures": "Seizures can result from epilepsy, head injuries, or underlying conditions like brain tumors or infections. Protect the person from injury during a seizure and seek medical attention immediately. If seizures are recurrent or severe, consult a doctor for evaluation and treatment.",
    "Dysphonia": "Dysphonia or Difficulty speaking can result from neurological disorders, stroke, or psychological factors like anxiety. Practice relaxation techniques and seek medical attention immediately if difficulty speaking is sudden or accompanied by other symptoms like weakness or confusion.",
    "confusion": "Confusion can result from various factors including medications, infections, or underlying conditions like dementia or delirium. Provide a calm and safe environment and seek medical attention if confusion is sudden or severe.",
    "Psychosis": "Psychosis or Personality changes can result from stress, trauma, or underlying conditions like depression, bipolar disorder, or neurological disorders. Provide emotional support and encourage the person to seek professional help if personality changes persist or interfere with daily functioning.",
    "hallucinations": "Hallucinations can result from mental health disorders like schizophrenia, substance abuse, or underlying conditions like dementia or brain tumors. Provide a calm and supportive environment and seek medical attention if hallucinations are severe or distressing.",
    "Suicidality": "Suicidality or Suicidal thoughts can result from depression, trauma, or underlying mental health disorders. Take any mention of suicide seriously and provide emotional support. Encourage the person to seek immediate help from a mental health professional or call emergency services.",
    "paranoia": "Paranoia can result from anxiety, schizophrenia, or underlying conditions like dementia or substance abuse. Provide reassurance and avoid confrontation. Encourage the person to seek professional help if paranoia is causing distress or interfering with daily life.",
    "insomnia": "Insomnia can result from stress, anxiety, depression, or underlying medical conditions like sleep apnea or restless legs syndrome. Practice good sleep hygiene and consider relaxation techniques. If insomnia persists, consult a doctor for evaluation and management.",
    "hypersomnia": "Hypersomnia, or excessive daytime sleepiness, can result from sleep disorders like narcolepsy, medications, or underlying conditions like depression or thyroid disorders. Maintain a regular sleep schedule and avoid caffeine or alcohol before bedtime. If hypersomnia persists, consult a doctor for evaluation and management.",
    "nightmares": "Nightmares can result from stress, trauma, medications, or underlying conditions like post-traumatic stress disorder (PTSD) or sleep disorders. Create a relaxing bedtime routine and avoid substances that can disrupt sleep. If nightmares persist and interfere with daily functioning, consult a doctor for evaluation and management.",
    "sleepwalking": "Sleepwalking can result from genetics, stress, sleep deprivation, or underlying sleep disorders like sleep apnea or restless legs syndrome. Create a safe sleep environment and maintain a regular sleep schedule. If sleepwalking poses a risk of injury or occurs frequently, consult a doctor for evaluation and management.",
    "bedwetting": "Bedwetting, or nocturnal enuresis, can result from genetics, stress, or underlying conditions like sleep disorders or bladder problems. Limit fluids before bedtime and encourage regular bathroom breaks. If bedwetting persists beyond childhood or is accompanied by other symptoms, consult a doctor for evaluation and management.",
    "Bruxism": "Teeth grinding, or bruxism, can result from stress, anxiety, or underlying sleep disorders like sleep apnea. Practice stress-reduction techniques and use a mouthguard at night to protect teeth. If teeth grinding is severe or causes jaw pain, consult a dentist for evaluation and management.",
    "restlessness": "Restlessness can result from anxiety, stress, medications, or underlying conditions like restless legs syndrome or hyperthyroidism. Practice relaxation techniques and maintain a regular sleep schedule. If restlessness persists and interferes with daily functioning, consult a doctor for evaluation and management.",
    "Labile": "Labile or Mood swings can result from hormonal changes, stress, medications, or underlying mental health conditions like bipolar disorder or borderline personality disorder. Practice stress-reduction techniques and seek professional help if mood swings are severe or interfere with daily functioning.",
    "irritability": "Irritability can result from stress, fatigue, hunger, or underlying mental health conditions like depression or anxiety. Practice self-care techniques and communicate openly with others about your needs. If irritability persists and affects relationships or daily functioning, consult a doctor for evaluation and management.",
    "Paroxysms": "Paroxysms or Panic attacks can result from stress, anxiety disorders, or underlying medical conditions like heart problems or thyroid disorders. Practice deep breathing techniques and seek professional help if panic attacks are recurrent or interfere with daily functioning.",
    "Isolation": "Isolation or Social withdrawal can result from stress, depression, or underlying mental health conditions like social anxiety disorder or autism spectrum disorder. Reach out to supportive friends or family members and consider seeking professional help if social withdrawal persists or worsens.",
    "fatigue": "Fatigue can result from lack of sleep, stress, poor nutrition, or underlying medical conditions like anemia or thyroid disorders. Practice good sleep hygiene and maintain a balanced diet. If fatigue persists despite these measures, consult a doctor for evaluation and management.",
    "weakness": "Weakness can result from lack of sleep, dehydration, or underlying medical conditions like anemia or muscular disorders. Stay hydrated, eat a balanced diet, and avoid overexertion. If weakness is severe or persistent, consult a doctor for evaluation and management.",
    "apathy": "Apathy can result from depression, stress, or underlying neurological conditions like Alzheimer's disease or Parkinson's disease. Engage in activities that you enjoy and seek professional help if apathy persists and interferes with daily functioning.",
    "Apathy": "Apathy or Loss of interest can result from depression, burnout, or underlying mental health conditions like anhedonia or major depressive disorder. Engage in activities that you enjoy and seek professional help if loss of interest persists and interferes with daily functioning.",
    "Remorse": "Remorse or Feelings of guilt can result from stress, trauma, or underlying mental health conditions like depression or anxiety. Practice self-compassion and seek professional help if feelings of guilt persist and interfere with daily functioning.",
    "hopelessness": "Feelings of hopelessness can result from depression, trauma, or underlying mental health conditions like major depressive disorder or post-traumatic stress disorder (PTSD). Reach out to supportive friends or family members and seek professional help if feelings of hopelessness persist and interfere with daily functioning.",
    "helplessness": "Feelings of helplessness can result from stress, trauma, or underlying mental health conditions like depression or anxiety. Practice self-care techniques and seek professional help if feelings of helplessness persist and interfere with daily functioning.",
    "worthlessness": "Feelings of worthlessness can result from depression, low self-esteem, or underlying mental health conditions like major depressive disorder. Practice self-compassion and seek professional help if feelings of worthlessness persist and interfere with daily functioning.",
    "agitation": "Agitation can result from stress, anxiety, or underlying mental health conditions like bipolar disorder or agitation. Practice relaxation techniques and seek professional help if agitation persists and interferes with daily functioning.",
    "mania": "Mania can result from bipolar disorder, stress, or underlying medical conditions like hyperthyroidism or brain injuries. Practice stress-reduction techniques and seek professional help if experiencing symptoms of mania like elevated mood, racing thoughts, or impulsive behavior.",
    "depression": "Depression can result from stress, trauma, or underlying medical conditions like major depressive disorder or bipolar disorder. Practice self-care techniques and seek professional help if experiencing symptoms of depression like persistent sadness, fatigue, or loss of interest in activities.",
    "anxiety": "Anxiety can result from stress, trauma, or underlying mental health conditions like generalized anxiety disorder or panic disorder. Practice relaxation techniques and seek professional help if experiencing symptoms of anxiety like excessive worry, restlessness, or panic attacks.",
    "Anxiety": "Anxiety or Panic disorder is characterized by recurrent panic attacks, which can result from stress, trauma, or underlying anxiety disorders. Practice deep breathing techniques and seek professional help for panic disorder if panic attacks are recurrent or interfere with daily functioning.",
    "Obsessions": "Obsessions or OCD is characterized by recurrent obsessive thoughts and compulsive behaviors, which can result from stress, trauma, or underlying anxiety disorders. Practice stress-reduction techniques and seek professional help for OCD if symptoms interfere with daily functioning.",
    "Traumatism": "Traumatism or PTSD can result from exposure to traumatic events such as combat, accidents, or abuse. Practice self-care techniques and seek professional help for PTSD if experiencing symptoms like flashbacks, nightmares, or hypervigilance.",
    "schizophrenia": "Schizophrenia is a mental disorder characterized by hallucinations, delusions, and disorganized thinking. Seek professional help for schizophrenia if experiencing symptoms like hearing voices, paranoia, or social withdrawal.",
    "Mania": "Mania or Bipolar disorder is a mood disorder characterized by episodes of mania and depression. Seek professional help for bipolar disorder if experiencing symptoms like elevated mood, decreased need for sleep, or impulsivity.",
    "Addiction": "Addiction or Substance abuse involves the misuse of drugs or alcohol, which can result from various factors including stress, trauma, or underlying mental health conditions. Seek professional help for substance abuse if experiencing difficulty controlling substance use or experiencing negative consequences.",
    "alcoholism": "Alcoholism is a chronic disease characterized by a strong craving for alcohol, loss of control over drinking, and withdrawal symptoms. Seek professional help for alcoholism if experiencing difficulty controlling alcohol consumption or experiencing negative consequences.",
    "Dependence": "Dependence or Drug addiction involves the compulsive use of drugs despite harmful consequences, which can result from various factors including genetic predisposition, stress, or trauma. Seek professional help for drug addiction if experiencing difficulty controlling drug use or experiencing negative consequences.",
    "Anorexia": "Anorexia or Eating disorders involve unhealthy eating behaviors and attitudes towards food and body weight, which can result from various factors including genetics, societal pressures, or underlying mental health conditions. Seek professional help for eating disorders if experiencing symptoms like restrictive eating, binge eating, or purging behaviors.",
    "Dysorexia": "Dysorexia or Anorexia nervosa is an eating disorder characterized by restricted food intake, fear of gaining weight, and distorted body image. Seek professional help for anorexia nervosa if experiencing symptoms like severe weight loss, obsessive calorie counting, or excessive exercise.",
    "Purgation": "Purgation or Bulimia nervosa is an eating disorder characterized by binge eating followed by purging behaviors such as vomiting or excessive exercise. Seek professional help for bulimia nervosa if experiencing symptoms like recurrent binge eating episodes, feelings of guilt or shame, or dental problems.",
    "Polyphagia": "Polyphagia or Binge-eating disorder is an eating disorder characterized by recurrent episodes of binge eating without compensatory purging behaviors. Seek professional help for binge-eating disorder if experiencing symptoms like eating large amounts of food in a short period, feeling a lack of control over eating, or distress about binge eating behaviors.",
    "Somnipathy": "Somnipathy or Insomnia disorder involves difficulty falling asleep or staying asleep, which can result from various factors including stress, anxiety, or underlying medical conditions. Seek professional help for insomnia disorder if experiencing persistent difficulty sleeping despite practicing good sleep hygiene.",
    "somnolence": "somnolence or Hypersomnia disorder involves excessive daytime sleepiness, which can result from various factors including sleep disorders, medications, or underlying medical conditions. Seek professional help for hypersomnia disorder if experiencing persistent excessive daytime sleepiness despite getting adequate sleep at night.",
    "narcolepsy": "Narcolepsy is a neurological disorder characterized by excessive daytime sleepiness, sudden loss of muscle tone (cataplexy), hallucinations, and sleep paralysis. Seek professional help for narcolepsy if experiencing symptoms like sudden sleep attacks, cataplexy, or disrupted nighttime sleep.",
    "Akathisia": "Akathisia or restless legs syndrome (RLS) is a neurological disorder characterized by uncomfortable sensations in the legs and an uncontrollable urge to move them, especially at night. Seek professional help for RLS if experiencing symptoms like leg discomfort, restlessness, or difficulty falling asleep.",
    "Chronodisruption": "Chronodisruption or Circadian rhythm sleep-wake disorders involve disruptions in the sleep-wake cycle, which can result from various factors including shift work, jet lag, or underlying medical conditions. Seek professional help for circadian rhythm sleep-wake disorders if experiencing persistent difficulty adjusting to a regular sleep-wake schedule.",
    "Apnea": "Apnea or Sleep-related breathing disorders involve disruptions in breathing during sleep, which can result from various factors including sleep apnea, obesity, or underlying medical conditions. Seek professional help for sleep-related breathing disorders if experiencing symptoms like snoring, gasping for air during sleep, or daytime sleepiness.",
    "parasomnias": "Parasomnias are sleep disorders characterized by abnormal behaviors, movements, or experiences during sleep, which can result from various factors including genetics, stress, or underlying medical conditions. Seek professional help for parasomnias if experiencing symptoms like sleepwalking, nightmares, or night terrors.",
    "Reflux": "Reflux or gastroesophageal reflux disease (GERD) is a digestive disorder characterized by the reflux of stomach acid into the esophagus, which can result in symptoms like heartburn, regurgitation, and chest pain. Seek professional help for GERD if experiencing persistent or severe symptoms despite lifestyle modifications or over-the-counter treatments.",
    "Ulcer": "Ulcer or Peptic ulcer disease involves the formation of sores or ulcers in the lining of the stomach or duodenum, which can result from various factors including infection with H. pylori bacteria, long-term use of NSAIDs, or excessive alcohol consumption. Seek professional help for peptic ulcer disease if experiencing symptoms like abdominal pain, bloating, or nausea.",
    "gastritis": "Gastritis is inflammation of the stomach lining, which can result from various factors including infection, excessive alcohol consumption, or long-term use of NSAIDs. Seek professional help for gastritis if experiencing symptoms like abdominal pain, nausea, vomiting, or loss of appetite.",
    "gastroenteritis": "Gastroenteritis, commonly known as the stomach flu, is inflammation of the stomach and intestines usually caused by viral or bacterial infections. Seek professional help for gastroenteritis if experiencing symptoms like diarrhea, vomiting, abdominal cramps, or fever.",
    "Dyspepsia": "Dyspepsia or irritable bowel syndrome (IBS) is a common digestive disorder characterized by abdominal pain, bloating, diarrhea, and constipation, which can result from various factors including stress, diet, or abnormal gut motility. Seek professional help for IBS if experiencing persistent or severe gastrointestinal symptoms.",
    "Colitis": "Colitis or inflammatory bowel disease (IBD) includes Crohn's disease and ulcerative colitis, which are chronic inflammatory conditions of the gastrointestinal tract characterized by abdominal pain, diarrhea, rectal bleeding, and weight loss. Seek professional help for IBD if experiencing symptoms like persistent diarrhea, abdominal pain, rectal bleeding, or unintended weight loss.",
    "diverticulitis": "Diverticulitis is inflammation or infection of small pouches that form in the walls of the colon, which can result from various factors including aging, obesity, or low-fiber diet. Seek professional help for diverticulitis if experiencing symptoms like abdominal pain, fever, nausea, or changes in bowel habits.",
    "constipation": "Constipation is difficulty passing stools or infrequent bowel movements, which can result from various factors including inadequate fiber intake, dehydration, or underlying medical conditions. Seek professional help for constipation if experiencing persistent difficulty passing stools or severe abdominal pain.",
    "diarrhea": "Diarrhea is loose, watery stools occurring more frequently than usual, which can result from various factors including infections, medications, or underlying digestive disorders. Seek professional help for diarrhea if experiencing persistent or severe symptoms like dehydration, abdominal pain, or bloody stools.",
    "hemorrhoids": "Hemorrhoids are swollen veins in the rectum or anus, which can result from various factors including straining during bowel movements, pregnancy, or obesity. Seek professional help for hemorrhoids if experiencing symptoms like rectal bleeding, pain, itching, or swelling.",
    "hepatitis": "Hepatitis is inflammation of the liver usually caused by viral infections, excessive alcohol consumption, or autoimmune diseases. Seek professional help for hepatitis if experiencing symptoms like fatigue, jaundice, abdominal pain, or nausea.",
    "cirrhosis": "Cirrhosis is scarring of the liver tissue usually caused by long-term liver damage from conditions like hepatitis, alcoholism, or fatty liver disease. Seek professional help for cirrhosis if experiencing symptoms like fatigue, abdominal swelling, jaundice, or confusion.",
    "gallstones": "Gallstones are hard deposits in the gallbladder or bile ducts, which can result from various factors including genetics, obesity, or high-cholesterol diet. Seek professional help for gallstones if experiencing symptoms like abdominal pain, nausea, vomiting, or jaundice.",
    "Nephrolithiasis": "Nephrolithiasis or Kidney stones are hard deposits of minerals and salts that form in the kidneys, which can result from various factors including dehydration, certain medical conditions, or dietary factors. Seek professional help for kidney stones if experiencing symptoms like severe abdominal or back pain, nausea, vomiting, or blood in urine.",
    "Cystitis": "Cystitis or urinary tract infection (UTI) is an infection of the urinary tract usually caused by bacteria, which can result in symptoms like frequent urination, burning sensation during urination, or cloudy urine. Seek professional help for UTI if experiencing symptoms like fever, back pain, or blood in urine.",
    "incontinence": "Incontinence involves loss of bladder or bowel control, which can result from various factors including aging, childbirth, or underlying medical conditions. Seek professional help for incontinence if experiencing persistent loss of bladder or bowel control.",
    "Impotence": "Impotence or Erectile dysfunction is the inability to achieve or maintain an erection sufficient for sexual intercourse, which can result from various factors including stress, relationship problems, or underlying medical conditions like diabetes or cardiovascular disease. Seek professional help for erectile dysfunction if experiencing persistent difficulty with sexual performance.",
    "Ejaculopathy": "Ejaculopathy or Premature ejaculation is the inability to delay ejaculation during sexual intercourse, which can result from various factors including stress, anxiety, or underlying medical conditions. Seek professional help for premature ejaculation if experiencing persistent difficulty controlling ejaculation.",
    "Venereal": "Venereal or sexually transmitted infections (STIS) are infections that spread through sexual contact, which can result from various pathogens including bacteria, viruses, or parasites. Seek professional help for STIs if experiencing symptoms like genital sores, discharge, burning sensation, or pain during urination.",
    "Salpingitis": "Salpingitis or pelvic inflammatory disease (PID) is an infection of the female reproductive organs usually caused by sexually transmitted bacteria, which can result in symptoms like pelvic pain, abnormal vaginal discharge, fever, or painful urination. Seek professional help for PID if experiencing symptoms like severe pelvic pain, high fever, or vomiting.",
    "endometriosis": "Endometriosis is a painful disorder in which tissue similar to the lining inside the uterus grows outside the uterus, which can result in symptoms like pelvic pain, painful periods, infertility, or pain during intercourse. Seek professional help for endometriosis if experiencing symptoms like severe pelvic pain, heavy periods, or difficulty becoming pregnant.",
    "Hyperandrogenism": "Hyperandrogenism or polycystic ovary syndrome (PCOS) is a hormonal disorder common among women of reproductive age, which can result in symptoms like irregular periods, excessive hair growth, acne, or polycystic ovaries. Seek professional help for PCOS if experiencing symptoms like irregular menstrual cycles, difficulty becoming pregnant, or signs of hormonal imbalance.",
    "Dysmenorrhea": "Dysmenorrhea or Menstrual disorders involve abnormal menstrual bleeding patterns or symptoms, which can result from various factors including hormonal imbalances, structural abnormalities, or underlying medical conditions. Seek professional help for menstrual disorders if experiencing symptoms like irregular periods, heavy bleeding, or severe menstrual cramps.",
    "menopause": "Menopause is the natural decline in reproductive hormones when a woman reaches her late 40s or early 50s, which can result in symptoms like hot flashes, night sweats, mood changes, or vaginal dryness. Seek professional help for menopause if experiencing symptoms that interfere with daily functioning or quality of life.",
    "complications": "complications or Pregnancy complications can arise during gestation, labor, or postpartum, which can result from various factors including maternal health, fetal development issues, or environmental factors. Seek professional help for pregnancy complications if experiencing symptoms like vaginal bleeding, severe abdominal pain, or decreased fetal movement.",
    "infertility": "Infertility is the inability to conceive after one year of unprotected intercourse, which can result from various factors including hormonal imbalances, structural abnormalities, or underlying medical conditions. Seek professional help for infertility if unable to conceive after one year of trying, or sooner if age or other factors warrant.",
    "Andrology": "Andrology or Men's health issues include a range of conditions affecting men's reproductive and sexual health, which can result from various factors including lifestyle choices, genetics, or underlying medical conditions. Seek professional help for men's health issues if experiencing symptoms like erectile dysfunction, fertility problems, or urinary issues.",
    "Gynecology": "Gynecology or Women's health issues include a range of conditions affecting women's reproductive and sexual health, which can result from various factors including hormonal changes, lifestyle choices, or underlying medical conditions. Seek professional help for women's health issues if experiencing symptoms like irregular periods, painful intercourse, or fertility problems.",
    "Pediatrics": "Pediatrics or Childhood illnesses include a range of common infections and conditions that affect children, which can result from various factors including viruses, bacteria, or environmental exposures. Seek professional help for childhood illnesses if experiencing symptoms like fever, rash, cough, or difficulty breathing.",
    "Immunopreventable": "Immunopreventable or Vaccination-preventable diseases are infectious diseases that can be prevented through vaccination, which can result from various pathogens including viruses and bacteria. Seek professional help for vaccination-preventable diseases if experiencing symptoms like fever, rash, cough, or other signs of infection.",
    "Ergopathogens": "Ergopathogens or Occupational diseases are health conditions that result from workplace exposures, which can include chemical hazards, physical hazards, or ergonomic factors. Seek professional help for occupational diseases if experiencing symptoms related to workplace exposures, and consult with occupational health specialists for preventive measures.",
    "Radiopathologies": "Radiopathologies or Radiation-related illnesses are health conditions that result from exposure to ionizing radiation, which can include acute radiation syndrome, radiation burns, or increased risk of cancer. Seek professional help for radiation-related illnesses if experiencing symptoms like nausea, vomiting, burns, or signs of radiation toxicity.",
    "Arbovirus": "Arbovirus or Vector-borne diseases are infectious diseases transmitted to humans through the bite of infected vectors such as mosquitoes, ticks, or fleas. Seek professional help for vector-borne diseases if experiencing symptoms like fever, rash, joint pain, or other signs of infection transmitted by vectors.",
    "Zoonoses": "Zoonoses or Zoonotic diseases are infectious diseases that can be transmitted from animals to humans, which can result from various pathogens including bacteria, viruses, or parasites. Seek professional help for zoonotic diseases if experiencing symptoms like fever, rash, gastrointestinal symptoms, or other signs of infection transmitted by animals.",
    "Geneticopathies": "Geneticopathies or Genetic disorders are health conditions caused by abnormalities in an individual's genetic makeup, which can result in a wide range of symptoms and complications. Seek professional help for genetic disorders if experiencing symptoms like developmental delays, intellectual disabilities, or other signs of genetic conditions.",
    "Autoimmunity": "Autoimmunity or Autoimmune diseases are conditions in which the immune system mistakenly attacks the body's own tissues, which can result in inflammation, tissue damage, and a range of symptoms affecting various organs and systems. Seek professional help for autoimmune diseases if experiencing symptoms like fatigue, joint pain, rash, or other signs of autoimmune conditions.",
    "Neuropathies": "Neuropathies or Neurological disorders are conditions that affect the brain, spinal cord, and nerves, which can result in a wide range of symptoms including headaches, seizures, movement disorders, or cognitive impairment. Seek professional help for neurological disorders if experiencing symptoms like persistent headaches, weakness, numbness, or difficulty with coordination.",
    "Cardiopathies": "Cardiopathies or Cardiovascular diseases are conditions that affect the heart and blood vessels, which can result in a wide range of symptoms including chest pain, shortness of breath, palpitations, or swelling in the extremities. Seek professional help for cardiovascular diseases if experiencing symptoms like chest pain, shortness of breath, or dizziness.",
    "Pneumopathies": "Pneumopathies or Respiratory diseases are conditions that affect the lungs and respiratory system, which can result in symptoms like cough, shortness of breath, chest pain, or wheezing. Seek professional help for respiratory diseases if experiencing symptoms like persistent cough, difficulty breathing, or chest pain.",
    "Enteropathies": "Enteropathies or Gastrointestinal diseases are conditions that affect the digestive system, which can result in symptoms like abdominal pain, bloating, diarrhea, constipation, or vomiting. Seek professional help for gastrointestinal diseases if experiencing symptoms like persistent abdominal discomfort, changes in bowel habits, or unexplained weight loss.",
    "Uropathies": "Uropathies or Urological diseases are conditions that affect the urinary tract and male reproductive system, which can result in symptoms like urinary frequency, urgency, painful urination, or erectile dysfunction. Seek professional help for urological diseases if experiencing symptoms like urinary symptoms, pelvic pain, or sexual dysfunction.",
    "Osteopathies": "Osteopathies or Musculoskeletal diseases are conditions that affect the muscles, bones, and joints, which can result in symptoms like pain, stiffness, swelling, or limited range of motion. Seek professional help for musculoskeletal diseases if experiencing symptoms like persistent joint pain, swelling, or difficulty with movement.",
    "Dermatopathies": "Dermatopathies or Dermatological diseases are conditions that affect the skin, hair, and nails, which can result in symptoms like rash, itching, redness, or changes in skin texture. Seek professional help for dermatological diseases if experiencing symptoms like persistent skin problems, unusual growths, or changes in moles.",
    "Hematopathies": " Hematopathies or Hematological diseases are conditions that affect the blood and blood-forming organs, which can result in symptoms like fatigue, weakness, pallor, or abnormal bleeding. Seek professional help for hematological diseases if experiencing symptoms like unexplained fatigue, frequent infections, or easy bruising.",
    "Endocrinopathies": "Endocrinopathies or Endocrine diseases are conditions that affect the endocrine glands and hormones, which can result in symptoms like fatigue, weight changes, heat intolerance, or changes in mood. Seek professional help for endocrine diseases if experiencing symptoms like hormonal imbalances, metabolic abnormalities, or changes in physical or mental health.",
    "Immunopathies": "Immunopathies or Immune system disorders are conditions that affect the body's immune response, which can result in symptoms like recurrent infections, inflammation, or autoimmune reactions. Seek professional help for immune system disorders if experiencing symptoms like frequent illnesses, unexplained inflammation, or autoimmune symptoms.",
    "Psychopathologies": "Psychopathologies or Psychological disorders are conditions that affect mental health and behavior, which can result in symptoms like mood changes, anxiety, hallucinations, or impaired cognitive function. Seek professional help for psychological disorders if experiencing symptoms like persistent emotional distress, changes in behavior, or difficulty with daily functioning."
}






# Function to preprocess text
def preprocess_text(text):
    # Tokenize text
    tokens = word_tokenize(text.lower())
    # Remove punctuation and stop words
    tokens = [word for word in tokens if word.isalnum() and word not in string.punctuation and word not in stop_words]
    # Lemmatize tokens
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    return tokens

# Function to match symptoms and provide diagnosis
def process_message(message):
    tokens = preprocess_text(message)
    for symptom, diagnosis in symptom_database.items():
        if symptom in tokens:
            return diagnosis
    return "I'm sorry, I'm not sure how to respond to that."

# Route for handling incoming messages
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data["message"]
    response = process_message(message)
    return jsonify({"response": response})




@app.route('/predict3', methods=['POST'])
def predict3():
    try:
        if 'file' not in request.files:
            return jsonify({'result': 'No file part'}), 400

        file = request.files['file']

        if file.filename == '':
            return jsonify({'result': 'No selected file'}), 400

        upload_folder = 'uploads'
        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)

        file_path = os.path.join(upload_folder, file.filename)
        file.save(file_path)

        class_name = get_prediction(file_path)
        return jsonify({'result': class_name}), 200
    
    except Exception as e:
        error_message = traceback.format_exc()
        print(error_message)
        print(e)
        
        return jsonify({'result': f"error in server! {str(e)}"}), 500


if __name__ == '__main__':
    app.run(port=552, debug=True)
