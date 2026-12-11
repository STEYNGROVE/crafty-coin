import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

vision=json.loads(
    (ROOT/"core/vision.json").read_text()
)

topics = [
    (
        'Memory',
        ('Remember three objects', 'Look at a spoon, a sock and a cup. Cover them with a cloth and say or point to what was there.'),
        ('Create a memory map', 'Pick six words from a topic you know. Draw the topic in the centre and link each word to a picture or clue.'),
        ('Compare two revision strategies', 'Study two similar sets of eight words. Reread one set and practise recalling the other. After a short break, count what you remember from each set.'),
    ),
    (
        'Understanding emotions',
        ('Name three feelings', 'Draw a happy, worried and surprised face for three imaginary characters. Say one thing each character might do next.'),
        ('Explore different perspectives', 'Two friends both want the last blue pencil. Write what each friend could be thinking and one question they could ask each other.'),
        ('Evaluate thinking habits', 'A fictional learner says, “I missed one answer, so I fail at everything.” Identify the jump in reasoning and write a fairer statement based on the evidence.'),
    ),
    (
        'Everyday wellbeing',
        ('Practise calm breathing', 'Sit comfortably and breathe normally. Trace one finger slowly with your eyes or hand. Stop if you feel uncomfortable.'),
        ('Design a balanced daily routine', 'Draw an imaginary school day with time for meals, rest, movement and something fun. Circle a spot where the plan could change.'),
        ('Create a healthy stress-management plan', 'Plan for a fictional week with two deadlines. Break one task into short steps, choose a break and identify someone the learner could ask for support.'),
    ),
    (
        'The human body',
        ('Identify five body parts', 'Point to or name five parts on a person you draw. Show what two of the parts help the character do.'),
        ('Explore how muscles work', 'Make a paper arm with a fold at the elbow. Move your own arm gently if comfortable and use the model to explain how a pull can bend a joint.'),
        ('Explain how body systems cooperate', 'Draw arrows linking the lungs, heart and leg muscles during a walk. Explain what the blood carries and where it goes.'),
    ),
    (
        'Physical activity',
        ('Practise gentle balance movements', 'With a trusted adult, sit with your feet supported or stand beside a sturdy chair. Reach gently toward a pretend star, then return to the middle.'),
        ('Design a safe movement circuit', 'Plan three low-impact movement stations, including a seated option and a rest station. Explain how everyone can choose their own pace.'),
        ('Plan a gradual fitness routine', 'Sketch a gentle fictional fitness plan for three weeks. Change one thing at a time and include rest days and reasons to adapt the plan.'),
    ),
    (
        'Computer science',
        ('Arrange instructions in order', 'Put three picture instructions for drawing a house in order. Ask someone to follow them and spot any missing step.'),
        ('Create a simple algorithm', 'Draw a small grid with a start and finish. Write arrow commands to reach the finish, then trace them to check the route.'),
        ('Build and debug a small program', 'Write a tiny program that counts items in a list, or trace it on paper. Try an empty list and a repeated item, then correct an error you find.'),
    ),
    (
        'Online safety',
        ('Identify a trusted adult', 'When a pretend game asks for your name and address, stop and tell a trusted grown-up. Practise what you could say.'),
        ('Recognize suspicious messages', 'A pretend message says you won a prize and must act immediately. Circle the pressure words, then explain how you would check with a trusted adult.'),
        ('Analyse a fictional phishing attempt', 'Read this fictional message: “Your school account closes now. Send your password to keep it.” Name two warning signs and describe how to check through an official channel.'),
    ),
    (
        'Scientific thinking',
        ('Observe an everyday object', 'Choose a safe object such as a wooden spoon. Draw its shape and name two things you can see or feel.'),
        ('Compare floating and sinking', 'With an adult, predict whether a cork and a metal spoon will float in a shallow bowl of water. Test both and compare your results with your predictions.'),
        ('Design a controlled experiment', 'Compare how far the same toy car rolls from two ramp heights. Use the same car and floor, release from the same mark on the ramp without pushing, and repeat each trial.'),
    ),
    (
        'Engineering',
        ('Build a paper tower', 'Fold one sheet of paper to make a tower. Test if it stands for five seconds, then change one fold and try again.'),
        ('Design a paper bridge', 'Span a gap between two books with one sheet of paper. Try a flat and a folded bridge and count how many identical blocks each holds.'),
        ('Compare structural design alternatives', 'Make two paper beams from equal sheets. Measure how each bends under the same small load and explain the trade-off between stiffness and shape.'),
    ),
    (
        'Creative expression',
        ('Draw an imaginary world', 'Draw a place where something surprising grows. Add a character and one thing they can do there.'),
        ('Create a visual story', 'Create three pictures showing a character facing a problem, trying something and seeing the result. Ask a trusted person what they understood.'),
        ('Develop an original design portfolio', 'Create two designs for a fictional library poster. Annotate your choices, compare legibility, and explain which design best serves the audience.'),
    ),
    (
        'Communication',
        ('Tell a short story', 'Use a drawing or toy to tell a story with a beginning, middle and end.'),
        ('Explain a process clearly', 'Explain how to make a paper bookmark in four steps. Ask someone to follow your explanation and improve the step that was hardest to understand.'),
        ('Write a structured argument', 'Write a short argument about a fictional school garden. Include a claim, evidence, a reasonable objection and a response.'),
    ),
    (
        'Mathematical reasoning',
        ('Count and group objects', 'Use eight blocks or drawings. Make groups of two, then count how many groups you made.'),
        ('Solve a measurement challenge', 'Measure the same book in centimetres and in paperclips. Compare the results and explain why the numbers differ.'),
        ('Compare mathematical models', 'Compare two fictional fares: 8 per trip or a 20 fee plus 5 per trip. Create a table for one to ten trips and explain when each model is cheaper.'),
    ),
    (
        'Money skills',
        ('Sort needs and wants', 'Sort pictures of water, shoes, a toy and a sticker into things you need and things you might like. Explain one choice.'),
        ('Plan a fictional shopping budget', 'You have 30 pretend units. Choose items from a list with bread at 12, fruit at 8, soap at 10 and a game at 15. Explain what you can afford and why.'),
        ('Build a simulated monthly budget', 'Make a fictional monthly budget with 100 income units, 55 for essentials and 20 for savings. Show how you would adjust it if essentials rise by 10.'),
    ),
    (
        'Entrepreneurship',
        ('Invent an imaginary shop', 'Draw an imaginary shop and three things it offers. Pretend to help someone choose an item.'),
        ('Design a fictional product', 'Design a fictional pencil case that solves a problem for classmates. Sketch it and ask a trusted person what would make it easier to use.'),
        ('Evaluate a simulated business model', 'A fictional repair club charges 20 per repair, spends 8 per repair and has 60 in fixed costs. Compare the results at four and ten repairs.'),
    ),
    (
        'Leadership',
        ('Practise taking turns', 'Take turns adding pieces to a shared picture. Practise saying whose turn is next.'),
        ('Plan a team challenge', 'Plan a paper-building challenge with a builder, materials helper and timekeeper. Let everyone choose or swap roles.'),
        ('Resolve a fictional team disagreement', 'A fictional team disagrees over two designs. Write a fair process that hears both sides and tests each idea against the same criteria.'),
    ),
    (
        'Personal safety',
        ('Identify safe helpers', 'Draw or name two trusted helpers. Practise saying, “I need help,” to one of them.'),
        ('Practise an emergency help message', 'In a pretend call with a trusted adult, explain what happened, where help is needed and whether anyone is hurt. Use made-up details and keep real lines free.'),
        ('Develop a household safety checklist', 'With an adult, list two safe ways out of a fictional home and a place to meet outside. Explain a backup plan if one route is blocked.'),
    ),
    (
        'Environmental responsibility',
        ('Sort reusable materials', 'Sort clean paper, cardboard and scraps into things you can reuse and things you would ask an adult how to handle.'),
        ('Observe local plant life', 'Observe a plant from a safe spot without touching it. Sketch its leaves and note the light and surroundings.'),
        ('Design a resource-saving project', 'Plan a one-week water-saving experiment. Use estimates or household readings with permission and compare similar days before and after your change.'),
    ),
    (
        'Independent living',
        ('Organize your belongings', 'Choose a few toys or drawings. Give each a home and show where two go after play.'),
        ('Plan a household task', 'Pick a safe chore such as sorting books. Write the materials, steps and how you will know it is finished.'),
        ('Create an independent living checklist', 'Make a checklist for a fictional first week living independently. Cover meals, laundry, transport and where to ask for help.'),
    ),
    (
        'Geography and cultures',
        ('Draw a map of a room', 'Draw a room from above. Add a door, a table and a line showing a route between them.'),
        ("Explore a country's geography", 'Using a map provided by a trusted adult or teacher, find a river and a city. Describe how the landscape might affect travel.'),
        ('Compare cultural perspectives', 'Compare two accounts of the same celebration from different people. Identify what they agree on and how their perspectives differ.'),
    ),
    (
        'Career exploration',
        ('Draw a future job', 'Draw someone doing a job you are curious about. Add one thing that person uses to help others.'),
        ('Explore three occupations', 'Choose three jobs. Write one skill and one usual task for each, and notice a skill two jobs share.'),
        ('Research a career learning pathway', 'Choose a career and use material provided by a teacher or trusted adult to compare two training routes by time, cost and entry requirements.'),
    ),
    (
        'Road safety',
        ('Recognize pedestrian signals', 'On paper, draw a walking signal and a stop signal. Practise waiting and asking a trusted adult before crossing.'),
        ('Identify road hazards in pictures', 'On a fictional street sketch, mark a parked van, a driveway and a bend. Explain where someone walking might be hard to see.'),
        ('Evaluate fictional road scenarios', 'A fictional driver approaches a crossing in rain. Explain how limited visibility and a wet road change the safest decisions.'),
    ),
    (
        'Ethical reasoning',
        ('Practise sharing fairly', 'Share six pretend apples between two toy characters. Show how you know the shares are fair.'),
        ('Discuss a fictional dilemma', 'Two fictional classmates need the same library book. Explain both perspectives and suggest a fair way to share access.'),
        ('Compare competing ethical choices', 'A fictional school has one spare laptop and two students who need it. Compare equal turns and priority by need, then justify a choice and its trade-off.'),
    ),
]

assert len(topics)==len(vision["academies"])==22

levels=[
    ("DISCOVER",4,7),
    ("EXPLORER",8,12),
    ("FUTURE",13,17)
]

missions=[]

for index,(academy,topic) in enumerate(
    zip(vision["academies"],topics),1
):
    subject,*activities=topic

    for (level, minimum, maximum), (objective, activity) in zip(
        levels, activities, strict=True
    ):
        missions.append({
            "id":f"ACA-{index:02d}-{level}",
            "academy":academy,
            "character":"Crafty",
            "level":level,
            "minimumAge":minimum,
            "maximumAge":maximum,
            "topic":subject,
            "objective":objective,
            "introduction":
                f"Explore {subject} with Crafty.",
            "activity":activity,
            "reflection":
                "Explain what you learned in your own words.",
            "assessment":
                "Describe one idea and how you could use it.",
            "adultSupport":
                "Ask a trusted adult for help when needed.",
            "offlineAvailable":True,
            "liveAIRequired":False,
            "financialReward":False,
            "cryptoEnabled":False,
            "status":"INTRODUCTORY_DRAFT"
        })

assert len(missions)==66

(ROOT/"education/curriculum.json").write_text(
    json.dumps(missions,indent=2)
)

# Refresh the academy catalogue used by the connected and offline apps.
learning_data = ROOT / "x/learning/data.json"
catalogue = json.loads(learning_data.read_text())
catalogue["academies"] = missions
learning_data.write_text(json.dumps(catalogue) + "\n")

print("PASS: 22 academies")
print("PASS: 66 introductory missions")
print("PASS: Three age pathways")
