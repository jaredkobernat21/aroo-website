# Beagle breed profile.
# Facts checked 2026-12-11:
# - AKC breed page: height 13 in & under / 13-15 in; weight under 20 lb (13") and 20-30 lb (15"); life 10-15 yrs.
# - AKC standard PDF: two varieties (13" and over 13 to 15"); eyes brown or hazel; ears set low, long, reaching nearly to
#   the nose; tail carried gaily with brush; coat close, hard, medium length; color "any allowed hound color",
#   merle and brindle disqualified.
# - AKC history article: small pack hounds hunted rabbit and hare in England; first AKC-registered Beagle (Blunder) 1885;
#   historical "pocket beagles" about 9 inches tall.
# - PetMD: obesity very common, ear infections (covered ear canal), epilepsy (often starts 1-5 yrs), cherry eye,
#   hypothyroidism, IVDD, hip dysplasia; moderate shedders; life 10-15.
# - VCA: obesity, cherry eye, MLS, epilepsy, hypothyroidism, IVDD, cataracts.
# - NBC health statement: CHIC requires hip evaluation (OFA or PennHIP), ACVO eye exam, MLS DNA test.
# - Craven et al. 2010 J R Soc Interface (PMC2871809): each nostril acquires spatially separate odor samples.
# - Kokocinska-Kusiak et al. 2021 Animals (PMC8388720): canine olfaction review.
# - Flegel et al. 2021 JVIM (PMID 34486182): Lafora disease in 28 Beagles, onset ~8 yrs, myoclonus, later decline.
# - Bader et al. 2010 PLoS One (PMID 20862248): ADAMTSL2 founder mutation causes MLS in Beagles (recessive).
# - Kuchtey et al. 2011 PLoS Genet (PMID 21379321): ADAMTS10 and primary open-angle glaucoma in a Beagle model.
# - USDA APHIS detector dogs: National Detector Dog Training Center trains dogs (mostly Beagles, "Beagle Brigade")
#   to find prohibited agricultural products at ports of entry.

AKC = "https://www.akc.org/dog-breeds/beagle/"
AKC_HIST = "https://www.akc.org/expert-advice/dog-breeds/beagle-history/"
AKC_STD = "https://images.akc.org/pdf/breeds/standards/Beagle.pdf"
NBC = "https://www.nationalbeagleclub.org/NBC-Health-Statement"
PETMD = "https://www.petmd.com/dog/breeds/beagle"
VCA = "https://vcahospitals.com/know-your-pet/beagle"
CRAVEN = "https://pmc.ncbi.nlm.nih.gov/articles/PMC2871809/"
OLF = "https://pmc.ncbi.nlm.nih.gov/articles/PMC8388720/"
LAFORA = "https://pubmed.ncbi.nlm.nih.gov/34486182/"
MLS = "https://pubmed.ncbi.nlm.nih.gov/20862248/"
GLAUCOMA = "https://pubmed.ncbi.nlm.nih.gov/21379321/"
APHIS = "https://www.aphis.usda.gov/plant-protection-quarantine/detector-dogs"
AVSAB = "https://avsab.org/resources/position-statements/"


def cite(label, url):
    return f'<sup><a href="{url}" rel="noopener">{label}</a></sup>'


BREED = {
    "slug": "beagle",
    "order": 8,
    "name": "Beagle",
    "group": "Hound",
    "aliases": ["Pocket Beagle"],
    "one_liner": "A world discovered through scent. Curious, expressive, and always following their nose.",
    "subheadline": "A world discovered through scent.",
    "intro": "Curious, expressive, and always interested in what lies beyond the next scent. The Beagle carries generations of working heritage shaped by discovery, persistence, and companionship. Explore the instincts behind their curiosity and discover how to give them a life full of meaningful experiences.",
    "photo": "beagle",
    "photo_alt": "Tan and white Beagle with long floppy ears, looking up happily while sitting on green grass in a harness",
    "title": "Understanding Your Beagle: Instincts, Behavior &amp; Care | aroo",
    "meta_description": "Discover your Beagle&rsquo;s natural scenting instincts, curious personality, vocal behaviors, favorite activities, and ways to give them a fulfilling life.",
    "updated": "2026-12-11",
    "updated_label": "December 11, 2026",
    "glance": [
        ("Official breed name", "Beagle", None),
        ("Breed group", "Hound", None),
        ("Hound type", "Scent hound", None),
        ("Origin", "England", None),
        ("Original purpose", "Tracking and hunting rabbits and hares", None),
        ("Size", "Small to medium", None),
        ("AKC height varieties", "13 in &amp; under; over 13 to 15 in", None),
        ("Typical weight", "Under 20 lb (13-inch); 20&ndash;30 lb (15-inch)", None),
        ("Typical lifespan", "About 10&ndash;15 years", None),
        ("Coat", "Close, hard, medium-length hound coat", None),
        ("Colors", "Any hound color: tricolor, lemon, red, tan and white, and more", None),
        ("Physical activity needs", "Moderate to high", 2.5),
        ("Mental stimulation needs", "High", 3),
        ("Scenting drive", "Generally very high", 4),
        ("Food motivation", "Often high", 3),
        ("Independence", "Moderate to high", 2.5),
        ("Vocal tendencies", "Often high", 3),
        ("Social engagement", "Generally high", 3),
        ("Grooming needs", "Low to moderate", 1.5),
        ("Shedding", "Moderate", 2),
        ("Trainability", "Responsive learners who need the right motivation", None),
    ],
    "sections": [
        {
            "id": "nature",
            "title": "Who they are",
            "items": [
                {
                    "id": "story",
                    "q": "Following the trail for generations: Beagle history",
                    "body": f"""
<p>The Beagle comes from England, from a long line of small pack hounds used to hunt rabbit and hare. The breed&rsquo;s exact origins aren&rsquo;t fully documented, but small scent hounds have been part of British hunting for centuries.{cite('AKC', AKC_HIST)}</p>
<p>Their compact size let hunters follow on foot instead of on horseback. The work rewarded:</p>
<ul>
<li>Strong scenting ability</li>
<li>Persistence on a trail</li>
<li>Physical endurance</li>
<li>Independent problem-solving</li>
<li>Vocal communication</li>
<li>Cooperation with other hounds</li>
<li>Curiosity about everything around them</li>
</ul>
<p>Unlike hounds that hunt mainly by sight, Beagles were bred to investigate and follow scent, often long after the animal itself was out of view. The first Beagle registered by the American Kennel Club, a dog named Blunder, was registered in 1885.{cite('AKC', AKC_HIST)}</p>
<p>Today, Beagles are beloved companions, and some still work as professional scent-detection dogs. Their surroundings have changed, but many keep the curiosity and investigative drive that shaped their history.</p>
""",
                },
                {
                    "id": "instincts",
                    "q": "It&rsquo;s in their nature: Beagle natural instincts",
                    "body": """
<h4>Scent tracking</h4>
<p>Beagles were developed to find and follow scent trails. Many become completely absorbed by an interesting smell.</p>
<h4>Searching</h4>
<p>Investigating spaces, objects, plants, and new places can be rewarding even when there&rsquo;s nothing to find.</p>
<h4>Persistence</h4>
<p>Following a trail takes sustained attention. Some Beagles keep at a rewarding scent or task for a long time.</p>
<h4>Independent decision-making</h4>
<p>Their work meant investigating without waiting for instructions, which can look like independence during training.</p>
<h4>Vocal communication</h4>
<p>Barking, howling, whining, and the distinctive hound bay helped hunters keep track of where the pack was and what it was doing.</p>
<h4>Social cooperation</h4>
<p>Beagles traditionally worked in packs, and many enjoy familiar people and compatible dogs.</p>
<h4>Pursuit</h4>
<p>Some are especially drawn to the movement and scent trails of small animals. Prevent uncontrolled chasing of wildlife and pets.</p>
<h4>Food seeking</h4>
<p>Many Beagles are strongly food-motivated, which makes food-based searching games especially engaging.</p>
<h4>Environmental exploration</h4>
<p>Even a backyard they visit every day can hold new information whenever new scents arrive.</p>
<p><em>These are common breed tendencies, not guaranteed behaviors. Your dog may show some, all, or very few of them.</em></p>
""",
                },
                {
                    "id": "talents",
                    "q": "What they were made to do",
                    "body": f"""
<p>Beagles may be especially well suited to:</p>
<ul>
<li>Scent tracking and tracking sports</li>
<li>Nose work and scent discrimination</li>
<li>Hidden-object searches</li>
<li>Detection work</li>
<li>Field trials</li>
<li>Outdoor exploring</li>
<li>Food-based problem-solving</li>
<li>Rally, trick training, and suitable agility</li>
</ul>
<h4>Beagles at work</h4>
<p>The U.S. Department of Agriculture trains detector dogs, many of them Beagles and often nicknamed the &ldquo;Beagle Brigade,&rdquo; to find prohibited food and agricultural products in luggage and cargo at ports of entry.{cite('USDA', APHIS)} Their size, scenting drive, and trainability suit the work, though professional roles depend on the individual dog&rsquo;s temperament, health, and training.</p>
<p>You don&rsquo;t need professional equipment to give your Beagle meaningful searching at home.</p>
""",
                },
            ],
        },
        {
            "id": "nose",
            "title": "They smell a different world",
            "intro": f"The science behind the Beagle sense of smell. People rely mostly on sight. Dogs gather a huge amount of information through smell, picking up traces of other animals, people, food, places they&rsquo;ve been, objects that moved, and animals that passed by earlier.{cite('Review', OLF)} That doesn&rsquo;t mean they interpret every scent perfectly, but it&rsquo;s a very different way of experiencing the world.",
            "science": {
                "label": "The research",
                "body": "<p>A 2010 study that modeled airflow through a dog&rsquo;s nose found that, while sniffing, each nostril collects a separate odor sample. Comparing the two may help dogs figure out which direction a smell is coming from. The same study found a distinct airflow pattern inside the nose during sniffing that carries odor toward the scent-detecting region.</p>",
                "refs": [("Craven et al., Journal of the Royal Society Interface, 2010", CRAVEN)],
            },
            "defs_label": "How a dog&rsquo;s nose gathers information",
            "defs": [
                ("Active sniffing", "Sniffing isn&rsquo;t just breathing. Dogs take rapid, repeated short breaths to pull in and examine odors."),
                ("Two separate samples", "Each nostril samples air from a slightly different place, which may help locate a scent&rsquo;s source."),
                ("Ground and air scent", "Dogs can follow odors on the ground or catch them drifting in the air. Beagles often show classic nose-to-the-ground tracking."),
                ("Scent memory", "Dogs learn to recognize specific odors and link them to places, objects, experiences, and rewards. That&rsquo;s the foundation of scent training."),
            ],
            "feature": "Your Beagle isn&rsquo;t just stopping to smell something. They&rsquo;re gathering information about the world around them.",
            "items": [
                {
                    "id": "why-beagles",
                    "q": "Why Beagles are so interested in scent",
                    "body": "<p>All dogs have impressive noses. Beagles were selectively bred for work that demanded sustained scent investigation and tracking, so their motivation to follow a smell is a big part of understanding their behavior. What looks like an ordinary patch of grass to you may be a whole story to your Beagle.</p>",
                },
            ],
        },
        {
            "id": "lost-in-scent",
            "title": "When their nose takes the lead",
            "intro": "Why do Beagles sniff everything and seem to stop listening? An interesting smell can be rewarding all by itself, and a Beagle may briefly put it ahead of everything else. Their hearing hasn&rsquo;t switched off, and they aren&rsquo;t ignoring you to be difficult.",
            "feature": "Sometimes the best walk isn&rsquo;t the one that goes the farthest. It&rsquo;s the one that gives them the most to discover.",
            "items": [
                {
                    "id": "looks-like",
                    "q": "What it can look like",
                    "body": """
<ul>
<li>Walking with their nose to the ground</li>
<li>Suddenly changing direction</li>
<li>Returning again and again to one spot</li>
<li>Slowing way down to investigate</li>
<li>Pulling toward a smell</li>
<li>Seeming to tune out familiar cues</li>
<li>Following a trail to the edge of the yard</li>
</ul>
""",
                },
                {
                    "id": "explore-safely",
                    "q": "Helping them explore safely",
                    "body": """
<ul>
<li>Use secure, well-fitted walking equipment.</li>
<li>Build real sniffing time into walks.</li>
<li>Practice recall in secure places first.</li>
<li>Reward them for checking in with you.</li>
<li>Use rewards your dog actually values.</li>
<li>Prevent roaming, and keep yard boundaries secure.</li>
<li>Offer structured scent games at home.</li>
</ul>
<p>A walk doesn&rsquo;t need to cover a set distance. Letting your Beagle investigate safe smells at their own pace is real mental exercise.</p>
""",
                },
            ],
        },
        {
            "id": "voice",
            "title": "Every sound tells a story",
            "intro": "Understanding the Beagle voice. Beagles are known for their vocal range, and the meaning of each sound depends on the moment. The sounds often overlap.",
            "defs_label": "The Beagle vocabulary",
            "defs": [
                ("Barking", "Short, sharp sounds that can go with alertness, excitement, frustration, fear, or a request for attention."),
                ("Baying", "A long, ringing hound call tied to tracking. It let hunters and other hounds follow the pack&rsquo;s progress."),
                ("Howling", "A sustained sound linked to social communication, responses to sounds, excitement, or being alone."),
                ("Whining", "Can signal anticipation, frustration, discomfort, anxiety, or a request for attention."),
            ],
            "feature": "Their voice is part of their heritage. Understanding why they&rsquo;re using it is more valuable than simply trying to silence it.",
            "items": [
                {
                    "id": "why-vocal",
                    "q": "Why do Beagles howl, bay, and bark so much?",
                    "body": """
<p>Possible reasons include:</p>
<ul>
<li>Finding an exciting scent</li>
<li>Anticipating food</li>
<li>Hearing unfamiliar sounds</li>
<li>Wanting company or attention</li>
<li>Excitement during play</li>
<li>Frustration</li>
<li>Distress when left alone</li>
<li>A learned habit</li>
<li>Physical discomfort</li>
</ul>
""",
                },
                {
                    "id": "support-voice",
                    "q": "Supporting healthy communication",
                    "body": f"""
<ul>
<li>Figure out what sets it off.</li>
<li>Provide meaningful enrichment.</li>
<li>Reward quiet, calm moments.</li>
<li>Reduce overwhelming noise and activity.</li>
<li>Avoid accidentally rewarding barking with attention.</li>
<li>Build comfort with being alone gradually.</li>
<li>Have your vet check sudden changes in vocalizing.</li>
</ul>
<p>Skip shock collars, intimidation, and punishment. Veterinary behavior experts warn these can increase fear and stress.{cite('AVSAB', AVSAB)}</p>
""",
                },
            ],
        },
        {
            "id": "pack",
            "title": "Discovery is often better together",
            "intro": "Understanding their pack heritage. Beagles historically hunted alongside other hounds, and many love company. Individual social preferences still vary: some enjoy group play, others prefer familiar friends or quieter time.",
            "defs_label": "Companionship vs. separation distress",
            "defs": [
                ("Enjoying company may look like", "Resting near their people, playing with compatible dogs, following family members, exploring outside together, and wanting to join in household life."),
                ("Separation distress may look like", "Persistent howling when alone, pacing, destruction near doors, escape attempts, heavy panting, not resting, or refusing food while you&rsquo;re gone."),
            ],
            "feature": "Their love of companionship should be nurtured, not turned into a requirement that they never spend a moment alone.",
            "items": [
                {
                    "id": "beagle-separation",
                    "q": "Beagle separation anxiety",
                    "body": "<p>Loving company isn&rsquo;t the same as separation anxiety. Build comfortable independence with gradual practice, predictable routines, and enrichment they can enjoy alone. A second dog isn&rsquo;t a guaranteed fix for separation distress. For significant distress, talk with your veterinarian or a qualified behavior professional, and never force a Beagle to socialize just because their ancestors worked in packs.</p>",
                },
            ],
        },
        {
            "id": "food",
            "title": "Always searching for something good",
            "intro": f"Beagle food motivation. Many Beagles are very interested in food, and the breed is prone to weight gain.{cite('PetMD', PETMD)} That interest reflects genetics, learned habits, feeding routines, and how rewarding it is to search and find. Finding hidden food combines searching, scent discrimination, and problem-solving.",
            "feature": "Their love of finding food can become one of their greatest enrichment opportunities when managed thoughtfully.",
            "items": [
                {
                    "id": "food-behaviors",
                    "q": "Common food-related behaviors",
                    "body": """
<ul>
<li>Investigating trash cans</li>
<li>Searching under furniture</li>
<li>Following every move in the kitchen</li>
<li>Begging at meals</li>
<li>Stealing food within reach</li>
<li>Hunting the yard for edible things</li>
<li>Getting excited during food prep</li>
</ul>
<p>None of this necessarily means your dog isn&rsquo;t being fed enough, and it isn&rsquo;t a character flaw.</p>
""",
                },
                {
                    "id": "healthy-food",
                    "q": "Supporting healthy food motivation and weight",
                    "body": """
<ul>
<li>Measure daily meals instead of free-feeding.</li>
<li>Use part of their regular food for training.</li>
<li>Serve meals in food puzzles.</li>
<li>Turn mealtime into scent searches.</li>
<li>Store trash and food securely.</li>
<li>Count treats in the daily total.</li>
<li>Check body condition regularly.</li>
<li>Ask your veterinarian about the right amount for your dog.</li>
</ul>
""",
                },
            ],
        },
        {
            "id": "independence",
            "title": "A curious mind with its own priorities",
            "intro": "Why are Beagles so stubborn? Often they aren&rsquo;t. Their work required independent scent investigation, and an interesting trail can simply be more motivating than a familiar cue.",
            "feature": "They aren&rsquo;t necessarily choosing to be difficult. They may simply be experiencing something you can&rsquo;t see.",
            "items": [
                {
                    "id": "helping-learn",
                    "q": "Helping them learn",
                    "body": f"""
<ul>
<li>Use rewards your dog truly values.</li>
<li>Start somewhere quiet.</li>
<li>Keep sessions short.</li>
<li>Reward them for choosing to pay attention.</li>
<li>Add distractions gradually.</li>
<li>Make exploring part of the reward.</li>
<li>Keep communication consistent.</li>
<li>Avoid punishment and intimidation.{cite('AVSAB', AVSAB)}</li>
</ul>
<h4>Using sniffing as a reward</h4>
<p>For many Beagles, permission to go sniff something is a powerful reward. Try asking for a moment of loose-leash walking or a check-in, then release them with &ldquo;go sniff.&rdquo;</p>
""",
                },
            ],
        },
        {
            "id": "happy",
            "title": "Happiness is in the discovery",
            "items": [
                {
                    "id": "what-they-love",
                    "q": "What makes Beagles happy",
                    "body": """
<p>What do Beagles love? Many enjoy:</p>
<h4>Following interesting scents</h4>
<p>Safe chances to investigate and track.</p>
<h4>Discovering hidden things</h4>
<p>Searching for toys or appropriate food.</p>
<h4>New places</h4>
<p>Different routes, trails, and secure outdoor spaces.</p>
<h4>Eating, and searching for food</h4>
<p>Food-based enrichment that engages their curiosity.</p>
<h4>Time with their people</h4>
<p>Joining in at home and outdoors.</p>
<h4>Compatible dog friends</h4>
<p>Some love canine company.</p>
<h4>Freedom to investigate</h4>
<p>Safe choices about where to explore.</p>
<h4>Learning through rewards</h4>
<p>Short, motivating training sessions.</p>
<h4>Variety</h4>
<p>New scents, objects, and activities, without needing intense exercise.</p>
<h4>Resting comfortably</h4>
<p>Even curious adventurers need downtime.</p>
""",
                },
                {
                    "id": "frustrations",
                    "q": "What they may struggle with",
                    "body": f"""
<h4>Walks with no time to sniff</h4>
<p>Being hurried past every smell takes away a major source of enrichment.</p>
<h4>Long stretches of inactivity</h4>
<p>Some struggle when their physical and mental needs go unmet.</p>
<h4>Being alone too long</h4>
<p>Some become distressed when separated from their companions.</p>
<h4>Too much confinement</h4>
<p>Long periods without breaks, movement, and enrichment can build frustration.</p>
<h4>Repetitive training</h4>
<p>Some tune out when activities lack variety or real rewards.</p>
<h4>Harsh handling</h4>
<p>Punishment and intimidation undermine confidence and trust.{cite('AVSAB', AVSAB)}</p>
<h4>Easy access to food and trash</h4>
<p>Creates both behavior and health risks.</p>
<h4>No safe outlets to explore</h4>
<p>Without them, some go looking for stimulation elsewhere.</p>
<h4>Overwhelming places</h4>
<p>Crowds, unfamiliar animals, loud noise, and chaos can be uncomfortable.</p>
<h4>Too little downtime</h4>
<p>Constant activity can lead to fatigue and overstimulation.</p>
<p><em>Behavior problems aren&rsquo;t always about exercise. Pain, anxiety, learned habits, medical conditions, and stress at home can all play a part.</em></p>
""",
                },
                {
                    "id": "signs",
                    "q": "What a content explorer may look like",
                    "body": """
<p>A fulfilled Beagle may show:</p>
<ul>
<li>Relaxed body posture</li>
<li>Healthy curiosity</li>
<li>Enjoyment of scent-based activities</li>
<li>Comfortable social interaction</li>
<li>Interest in appropriate exploring</li>
<li>The ability to engage and then disengage</li>
<li>Settling after activity</li>
<li>Resting comfortably on their own</li>
<li>Normal appetite and sleep</li>
<li>Confidence in familiar places</li>
</ul>
<h4>Possible signs of stress or unmet needs</h4>
<ul>
<li>Persistent escape attempts</li>
<li>Excessive howling or barking</li>
<li>Repetitive pacing</li>
<li>Destructive chewing</li>
<li>Digging at fences</li>
<li>Trouble settling</li>
<li>Compulsive searching</li>
<li>Intense frustration around food</li>
<li>Distress when left alone</li>
<li>Withdrawing from activities</li>
<li>Sudden appetite changes</li>
<li>Unusual tiredness</li>
</ul>
<p>These can also reflect medical problems, discomfort, anxiety, learned habits, or stress at home. See your veterinarian for persistent or sudden changes.</p>
""",
                },
            ],
        },
        {
            "id": "behavior",
            "title": "What is your Beagle telling you?",
            "intro": "Common Beagle behavior, what may be behind it, and how to help. These are possible explanations, not diagnoses.",
            "items": [
                {"id": "sniff", "q": "Why does my Beagle sniff everything?",
                 "body": "<p>Dogs gather a lot of information through scent, and a Beagle&rsquo;s tracking heritage makes investigating especially rewarding.</p>"},
                {"id": "nose-ground", "q": "Why does my Beagle walk with their nose on the ground?",
                 "body": "<p>They may be reading traces left by animals, people, food, or earlier activity in the area.</p>"},
                {"id": "ignore-sniffing", "q": "Why does my Beagle ignore me when sniffing?",
                 "body": "<p>The smell may simply be more rewarding than your cue in that moment. Practice in secure places and add distractions gradually.</p>"},
                {"id": "howl", "q": "Why does my Beagle howl?",
                 "body": "<p>Howling can be social communication, a response to sounds, excitement, separation distress, or a learned habit.</p>"},
                {"id": "bay", "q": "Why does my Beagle bay?",
                 "body": "<p>Baying is the classic hound call linked to searching and tracking. It can also come out with excitement.</p>"},
                {"id": "bark", "q": "Why does my Beagle bark at everything?",
                 "body": "<p>Barking can mean alertness, excitement, frustration, fear, anticipation, or a bid for attention. Look at the situation and their whole body language.</p>"},
                {"id": "hungry", "q": "Why is my Beagle always hungry?",
                 "body": "<p>Individual biology, learned habits, routines, and easy opportunities all feed into it. Sudden or unusual appetite changes need a vet visit.</p>"},
                {"id": "steal", "q": "Why does my Beagle steal food?",
                 "body": "<p>Food within reach is a big reward. Store food securely and reward better choices, like going to a mat during meals.</p>"},
                {"id": "eat-outside", "q": "Why does my Beagle eat things outside?",
                 "body": "<p>Curiosity, food-seeking, and mouthing all contribute. Unknown things can be dangerous, so manage access and call your vet if you think they ate something harmful.</p>"},
                {"id": "run-away", "q": "Why does my Beagle run away?",
                 "body": "<p>Exciting smells, exploring, chasing, or a past escape that worked can all play a part. Keep management secure even if they&rsquo;ve practiced recall. If your dog gets loose, see our <a href=\"/guides/lost-dog-topeka/\">Topeka</a> or <a href=\"/guides/lost-dog-lawrence/\">Lawrence</a> lost dog guide.</p>"},
                {"id": "dig-fence", "q": "Why does my Beagle dig under the fence?",
                 "body": "<p>Digging can reach interesting smells, open up exploring, or create an escape route. Reinforce the fence line and offer a digging spot instead.</p>"},
                {"id": "follow", "q": "Why does my Beagle follow me everywhere?",
                 "body": "<p>They may enjoy your company, expect something good, or have learned that staying close pays off. Persistent distress when apart may need professional support.</p>"},
                {"id": "stubborn", "q": "Why does my Beagle seem stubborn?",
                 "body": "<p>They may be distracted, under-motivated, unsure what the cue means, or busy with something more rewarding. Adjust the setting and rewards instead of assuming disobedience.</p>"},
                {"id": "pull", "q": "Why does my Beagle pull on the leash?",
                 "body": "<p>Smells draw them forward, and pulling becomes a habit when it keeps getting them there. Reward loose-leash moments with permission to sniff.</p>"},
                {"id": "roll", "q": "Why does my Beagle roll in smelly things?",
                 "body": "<p>Lots of dogs do it, and nobody knows exactly why.</p>"},
                {"id": "rabbits", "q": "Why does my Beagle chase rabbits?",
                 "body": "<p>Beagles were bred to find and pursue rabbits and hares. Prevent uncontrolled chasing and offer tracking and scent games instead.</p>"},
                {"id": "sleep", "q": "Why does my Beagle sleep so much?",
                 "body": "<p>Dogs need a lot of rest, and it varies with age, activity, and health. Unusual tiredness or a sudden change in sleep needs a vet visit.</p>"},
                {"id": "lick", "q": "Why does my Beagle lick everything?",
                 "body": "<p>Licking can be exploring, food-seeking, habit, excitement, or stress. Persistent, excessive licking can also have a medical cause.</p>"},
                {"id": "toys", "q": "Why does my Beagle destroy toys?",
                 "body": "<p>Chewing, exploring, play, and persistence all contribute. Choose sturdy, appropriately sized toys and remove broken pieces.</p>"},
                {"id": "zoomies", "q": "Why does my Beagle get the zoomies?",
                 "body": "<p>Sudden bursts of running often come with excitement, play, or a change of activity. Give them safe space and good footing.</p>"},
                {"id": "sad", "q": "Why does my Beagle look sad?",
                 "body": "<p>Those soulful eyes are just their face. Judge how your dog feels by appetite, activity, body language, and changes from their normal behavior, not expression alone.</p>"},
                {"id": "come-inside", "q": "Why won&rsquo;t my Beagle come inside?",
                 "body": "<p>Outside is full of smells. Reward coming in generously, and keep routines predictable so going inside isn&rsquo;t always the end of the fun.</p>"},
            ],
        },
        {
            "id": "needs",
            "title": "A nose, a body, and a sense of belonging",
            "intro": "Their three essential needs: physical, mental, and emotional.",
            "feature": "A fulfilling life isn&rsquo;t about keeping their nose busy every second. It&rsquo;s about giving them opportunities to discover, connect, move, and rest.",
            "items": [
                {
                    "id": "physical",
                    "q": "Physical fulfillment",
                    "body": """
<p><strong>Give their body opportunities to explore.</strong> Beagle exercise needs are moderate to high. Consider:</p>
<ul>
<li>Daily walks with sniffing time</li>
<li>Suitable hikes</li>
<li>Secure backyard exploring</li>
<li>Supervised play</li>
<li>Controlled tracking games</li>
<li>Age-appropriate agility</li>
<li>Low-impact outdoor activities</li>
</ul>
<p>Adjust for age, health, body condition, fitness, and temperature.</p>
""",
                },
                {
                    "id": "mental",
                    "q": "Mental fulfillment",
                    "body": """
<p><strong>Give their nose something to discover.</strong> Beagle mental stimulation can include:</p>
<ul>
<li>Scent trails and hidden-food searches</li>
<li>Learning toys by name</li>
<li>Food puzzles and snuffle mats</li>
<li>Tracking games</li>
<li>Safe exploring</li>
<li>Learning new cues</li>
<li>Structured searching</li>
</ul>
<p>Don&rsquo;t rely only on food. Toys and interesting places are enriching too, and they help with weight.</p>
""",
                },
                {
                    "id": "emotional",
                    "q": "Emotional fulfillment",
                    "body": """
<p><strong>Give them companionship and security.</strong> Support their well-being with:</p>
<ul>
<li>Positive time with people</li>
<li>Predictable routines</li>
<li>Reward-based training</li>
<li>Healthy independence</li>
<li>Comfortable resting spaces</li>
<li>Respect for their preferences</li>
<li>Appropriate social experiences</li>
<li>Enough sleep and uninterrupted downtime</li>
</ul>
""",
                },
            ],
        },
        {
            "id": "activities",
            "title": "Follow their curiosity",
            "intro": "Beagle enrichment activities and scent games to try, with what each one engages.",
            "items": [
                {"id": "sniffari", "q": "The sniffari",
                 "body": "<p>A relaxed walk focused on sniffing, not distance or speed.</p><p><strong>Engages:</strong> curiosity, exploration, and independent discovery.</p>"},
                {"id": "scent-trail", "q": "The backyard scent trail",
                 "body": "<p>Lay a short trail with part of their regular food in a clean, secure area. Add gentle turns as they get the hang of it.</p><p><strong>Engages:</strong> tracking, concentration, and scenting.</p>"},
                {"id": "hidden-toy", "q": "Find the hidden toy",
                 "body": "<p>Hide a favorite toy somewhere reachable and encourage them to find it.</p><p><strong>Engages:</strong> scenting and problem-solving.</p>"},
                {"id": "boxes", "q": "The cardboard box search",
                 "body": "<p>Put a toy or a bit of their food in one of several open boxes. Supervise so they don&rsquo;t eat the cardboard.</p><p><strong>Engages:</strong> scent discrimination and independent exploring.</p>"},
                {"id": "which-hand", "q": "Which hand?",
                 "body": "<p>Hide a small reward in one closed hand and let them find the right one by smell.</p><p><strong>Engages:</strong> scent discrimination and communication.</p>"},
                {"id": "snuffle", "q": "The snuffle mat",
                 "body": "<p>Serve part of a meal in a snuffle mat.</p><p><strong>Engages:</strong> food searching and mental stimulation.</p>"},
                {"id": "hide-seek", "q": "Hide-and-seek",
                 "body": "<p>Have a familiar person hide somewhere safe, then encourage your Beagle to find them.</p><p><strong>Engages:</strong> searching, recall, and companionship.</p>"},
                {"id": "toy-basket", "q": "The toy basket search",
                 "body": "<p>Put their favorite toy among other safe objects and ask them to find it.</p><p><strong>Engages:</strong> scent discrimination and problem-solving.</p>"},
                {"id": "garden", "q": "The discovery garden",
                 "body": "<p>Set up a secure corner of the yard with safe textures, toys, and things to investigate.</p><p><strong>Engages:</strong> curiosity and exploration.</p>"},
                {"id": "digging", "q": "The digging station",
                 "body": "<p>A designated patch of soil or sand with buried toys for supervised digging.</p><p><strong>Engages:</strong> digging and investigation.</p>"},
                {"id": "nose-work", "q": "Beginner nose work",
                 "body": "<p>Try a beginner nose work class or kit. Avoid concentrated essential oils and other unsafe substances.</p><p><strong>Engages:</strong> scent recognition and searching.</p>"},
                {"id": "new-route", "q": "The new-route adventure",
                 "body": "<p>Now and then, take a different route that suits their comfort and fitness.</p><p><strong>Engages:</strong> discovery and movement.</p>"},
                {"id": "puzzle", "q": "Food puzzle challenge",
                 "body": "<p>Use part of their daily food in a puzzle feeder.</p><p><strong>Engages:</strong> problem-solving and food motivation.</p>"},
                {"id": "recall-release", "q": "Recall and release",
                 "body": "<p>In a secure space, call them, reward, then let them go back to sniffing. Coming to you stops meaning the fun is over.</p><p><strong>Engages:</strong> cooperation and choosing to engage.</p>"},
                {"id": "obstacle", "q": "Low-impact obstacle course",
                 "body": "<p>Simple challenges with stable, dog-safe equipment.</p><p><strong>Engages:</strong> coordination, confidence, and exploring.</p>"},
                {"id": "calm-after", "q": "Calm after discovery",
                 "body": "<p>After activity, offer water, a comfy bed, and quiet time to rest.</p><p><strong>Engages:</strong> emotional regulation and recovery.</p>"},
                {
                    "id": "day",
                    "q": "A day in their life: a little discovery every day",
                    "body": """
<h4>Morning</h4>
<ul><li>Outdoor walk with plenty of sniffing</li><li>Measured breakfast</li><li>Short search game or training session</li></ul>
<h4>Midday</h4>
<ul><li>Independent rest</li><li>Bathroom break</li><li>Food puzzle or hidden-toy search</li></ul>
<h4>Afternoon</h4>
<ul><li>Outdoor exploring or a new walking route</li><li>Supervised scent game</li><li>Comfortable recovery time</li></ul>
<h4>Evening</h4>
<ul><li>Measured dinner</li><li>Relaxed family time</li><li>Gentle enrichment</li><li>Final bathroom break</li><li>Comfortable, uninterrupted rest</li></ul>
<p><em>An example, not a prescription. Exercise, feeding, and enrichment needs vary with age, health, temperament, and lifestyle.</em></p>
""",
                },
            ],
        },
        {
            "id": "looks",
            "title": "Every feature has a story",
            "intro": f"Beagle coat colors and features. The breed standard accepts any hound color, while merle and brindle patterns are disqualified.{cite('Breed standard', AKC_STD)} Coat color doesn&rsquo;t tell you anything about intelligence, temperament, scenting ability, or health.",
            "swatches_label": "Common colors",
            "swatches": [
                ("beagle-tri", "Tricolor", "Black saddle, tan head and sides, white legs, chest, and tail tip. The classic Beagle look."),
                ("beagle-choc", "Chocolate tricolor", "Like a tricolor, with chocolate-brown in place of black."),
                ("beagle-lemon", "Lemon and white", "Pale cream to light yellow with white."),
                ("beagle-red", "Red and white", "Rich red-orange with white."),
                ("beagle-tan", "Tan and white", "Warm tan with white, a common two-color pattern."),
            ],
            "items": [
                {
                    "id": "ears",
                    "q": "Why do Beagles have long ears?",
                    "body": f"<p>The standard describes long, low-set ears that reach nearly to the tip of the nose when drawn forward.{cite('Breed standard', AKC_STD)} A popular explanation is that long ears help stir scent up toward the nose when a hound works close to the ground. It&rsquo;s a traditional idea rather than a proven scientific finding.</p>",
                },
                {
                    "id": "eyes",
                    "q": "Their expressive eyes",
                    "body": f"<p>Beagle eyes are brown or hazel, with a gentle, pleading expression.{cite('Breed standard', AKC_STD)} People find them very expressive, but a face alone can&rsquo;t tell you how a dog feels.</p>",
                },
                {
                    "id": "tail",
                    "q": "Why do Beagles have white-tipped tails?",
                    "body": "<p>Many Beagles have a white-tipped tail, carried happily upright. The traditional explanation is that it made hounds easier to spot in tall grass and brush during a hunt. Not every Beagle has one, and that&rsquo;s fine.</p>",
                },
                {
                    "id": "body-coat",
                    "q": "Their compact body and coat",
                    "body": f"<p>Their compact, sturdy build suited a small hunting hound. The coat is close, hard, and medium in length,{cite('Breed standard', AKC_STD)} easy to care for but still a moderate shedder.</p>",
                },
            ],
        },
        {
            "id": "sizes",
            "title": "One breed. Two recognized height varieties.",
            "intro": f"Beagle size varieties. The AKC recognizes two varieties within the same breed, not two separate breeds.{cite('Breed standard', AKC_STD)}",
            "defs_label": "AKC varieties",
            "defs": [
                ("13-inch variety", "Beagles 13 inches or less at the shoulder, typically under 20 pounds."),
                ("15-inch variety", "Beagles over 13 inches and up to 15 inches at the shoulder, typically 20&ndash;30 pounds."),
            ],
            "items": [
                {
                    "id": "pocket",
                    "q": "Pocket Beagle vs. regular Beagle",
                    "body": f"<p>&ldquo;Pocket beagles&rdquo; were historical small hounds, some about nine inches tall.{cite('AKC', AKC_HIST)} Today the term is used informally by some breeders and sellers. It isn&rsquo;t a separate AKC breed or an official third size variety, and a dog sold under that label doesn&rsquo;t come with a predictable adult size, health, or temperament. Prioritize responsible breeding and health testing over tiny size.</p>",
                },
            ],
        },
        {
            "id": "hounds",
            "title": "Different ways of discovering the world",
            "intro": "Scent hound vs. sight hound, and how the Beagle compares with the Basset Hound. These describe traditional working emphasis, not strict limits: every dog uses both nose and eyes, and no group shares one personality.",
            "tables": [
                {
                    "label": "Scent hounds vs. sight hounds",
                    "cols": ["", "Scent hounds", "Sight hounds"],
                    "rows": [
                        ["How they hunted", "Found and followed animals mainly by smell", "Spotted animals by sight and ran them down with speed"],
                        ["Working strengths", "Sustained investigation, tracking, persistence", "Visual attention, acceleration, pursuit"],
                        ["Examples", "Beagle, Bloodhound, Basset Hound, coonhounds, foxhounds", "Greyhound, Whippet, Saluki, Afghan Hound, Borzoi"],
                    ],
                },
                {
                    "label": "Beagle vs. Basset Hound",
                    "cols": ["", "Beagle", "Basset Hound"],
                    "rows": [
                        ["Breed group", "Hound", "Hound"],
                        ["Origin", "England", "France"],
                        ["Traditional purpose", "Tracking and hunting small game", "Tracking and hunting small game"],
                        ["Build", "Compact and fairly athletic", "Long-bodied and low to the ground"],
                        ["Movement", "Generally more active and agile", "Generally slower and deliberate"],
                        ["Scenting motivation", "Often high", "Often high"],
                        ["Vocal tendencies", "Often expressive", "Often expressive"],
                        ["Food motivation", "Frequently high", "Frequently high"],
                    ],
                    "note": "General tendencies, not a scientific ranking. Individual dogs vary.",
                },
            ],
            "items": [],
        },
        {
            "id": "care",
            "title": "Yard, health &amp; everyday care",
            "items": [
                {
                    "id": "backyard",
                    "q": "A world of discovery right outside",
                    "body": """
<p>For a Beagle, the backyard can be a place to investigate, search, move, play, and rest. Beagle backyard enrichment ideas:</p>
<h4>Secure boundaries</h4>
<p>Fencing and gates suited to your dog&rsquo;s digging and climbing. Check the base of the fence often.</p>
<h4>Scent exploration spots</h4>
<p>Safe places for supervised hidden-object searches.</p>
<h4>Interesting textures</h4>
<p>Dog-safe surfaces and objects to investigate.</p>
<h4>A digging station</h4>
<p>A designated spot for diggers.</p>
<h4>Safe landscaping</h4>
<p>Dog-safe plants, and no access to chemicals, trash, mushrooms, or hazards.</p>
<h4>Open space</h4>
<p>A clear area for supervised activity.</p>
<h4>Shade and water</h4>
<p>Comfortable shady spots and fresh water.</p>
<h4>Secure food and trash</h4>
<p>No access to scraps, compost, or anything harmful.</p>
<h4>Clean grass</h4>
<p>Regular removal of dog waste. A cleaner yard is a nicer place for a nose-to-the-ground explorer.</p>
<h4>Time together</h4>
<p>Spend time outside with them rather than expecting the yard alone to meet their needs.</p>
<p><strong>Your Beagle doesn&rsquo;t need an enormous backyard. They need a safe world filled with meaningful things to discover.</strong></p>
<h4>More discovery. Less mess.</h4>
<p>aroo keeps yards clean so dogs can spend more time exploring, playing, and enjoying the world alongside their people. <a href="/#services">Explore our cleanup services</a>.</p>
""",
                },
                {
                    "id": "health",
                    "q": "Supporting a lifetime of discovery: health and everyday care",
                    "body": f"""
<h4>Beagle weight management</h4>
<p>Obesity is very common in Beagles.{cite('PetMD', PETMD)} Measure meals, keep them active, check body condition, and ask your veterinarian about their ideal weight. Extra weight can also worsen joint and spinal problems.{cite('VCA', VCA)}</p>
<h4>Ear health</h4>
<p>Their long ears cover the ear canal and reduce airflow, which makes ear infections more likely.{cite('PetMD', PETMD)} Watch for scratching, head shaking, redness, odor, or discharge, and follow your vet&rsquo;s cleaning advice rather than scrubbing.</p>
<h4>Epilepsy</h4>
<p>Beagles can be more prone to epilepsy than many breeds, often starting between 1 and 5 years old.{cite('PetMD', PETMD)} Any suspected seizure needs a vet visit. <strong>A seizure lasting more than a few minutes, repeated seizures, or not recovering normally is an emergency.</strong> In Topeka or Lawrence, see our <a href="/guides/emergency-vet-topeka/">Topeka</a> and <a href="/guides/emergency-vet-lawrence/">Lawrence</a> emergency vet guides.</p>
<h4>Lafora disease</h4>
<p>An inherited, progressive neurological disease seen in some Beagles. In one study of 28 affected Beagles, signs began around age 8 with sudden muscle jerks, sometimes followed by seizures, coordination problems, and changes in vision, hearing, and behavior.{cite('Research', LAFORA)} A DNA test is available, and risk depends on a dog&rsquo;s family line.</p>
<h4>Intervertebral disc disease</h4>
<p>Beagles can develop spinal disc problems.{cite('PetMD', PETMD)} See your vet for back pain, trouble walking, weakness, or reluctance to move. <strong>Sudden weakness or paralysis is urgent.</strong></p>
<h4>Hip health</h4>
<p>Hip dysplasia can occur.{cite('PetMD', PETMD)} Keep them lean and ask about screening and activity.</p>
<h4>Eye health</h4>
<p>Cherry eye, a prolapsed tear gland in the corner of the eye, is common in Beagles.{cite('PetMD', PETMD)} An inherited form of glaucoma has also been studied in Beagles.{cite('Research', GLAUCOMA)} Sudden eye pain, cloudiness, redness, or vision changes need prompt care.</p>
<h4>Thyroid health</h4>
<p>Hypothyroidism is common in the breed.{cite('PetMD', PETMD)} Changes in weight, energy, skin, or coat deserve a vet visit.</p>
<h4>Musladin-Lueke syndrome (MLS)</h4>
<p>An inherited condition, caused by a known recessive gene mutation in Beagles, that affects connective tissue and can cause thick, tight skin, stiff joints, and an unusual tiptoe gait.{cite('Research', MLS)} It doesn&rsquo;t affect most Beagles, and a DNA test can identify carriers.</p>
<h4>Genetic health screening</h4>
<p>The National Beagle Club of America&rsquo;s health statement asks breeders for a hip evaluation, an eye exam by a board-certified veterinary ophthalmologist, and an MLS DNA test.{cite('NBC', NBC)} If you&rsquo;re getting a puppy, ask to see the results.</p>
<h4>Coat, dental, and paw care</h4>
<p>Weekly brushing handles shedding. Follow your vet&rsquo;s dental advice, and check paws after outdoor adventures.</p>
<h4>Outdoor safety</h4>
<p>Nose-to-the-ground explorers can find toxic plants, sharp objects, and discarded food. Supervise, and clear hazards from the yard.</p>
""",
                },
                {
                    "id": "life-stages",
                    "q": "Curiosity at every age",
                    "body": """
<h4>Puppyhood</h4>
<p>Beagle puppies are building coordination, social skills, confidence, and an understanding of their world. Focus on:</p>
<ul><li>Positive, gradual socialization</li><li>Secure exploring</li><li>Reward-based training</li><li>Appropriate chewing outlets</li><li>Gentle handling</li><li>Early recall games</li><li>Plenty of rest</li><li>Age-appropriate activity</li></ul>
<p>Simple, safe search games are a great start, as long as they don&rsquo;t overwhelm.</p>
<h4>Adolescence</h4>
<p>Young Beagles often get more independent, curious, and food-driven. Work on:</p>
<ul><li>Secure walking habits</li><li>Recall</li><li>Loose-leash walking</li><li>Choosing to pay attention</li><li>Appropriate social experiences</li><li>Consistent communication</li><li>Learning to settle</li></ul>
<p>Recheck fences and walking gear as they grow.</p>
<h4>Adulthood</h4>
<p>Adults do best with regular movement, scent enrichment, social time, measured meals, and predictable rest.</p>
<h4>Senior years</h4>
<p>Older Beagles may enjoy:</p>
<ul><li>Shorter sniffing walks</li><li>Gentle search games</li><li>Low-impact enrichment</li><li>Supportive bedding</li><li>Easy outdoor access</li><li>Closer attention to weight and mobility</li><li>Continued social time</li><li>Regular vet checkups</li></ul>
<p>Scent games stay meaningful even when stamina fades.</p>
""",
                },
                {
                    "id": "misconceptions",
                    "q": "Beyond the familiar face: common misconceptions",
                    "body": f"""
<h4>&ldquo;Beagles aren&rsquo;t smart.&rdquo;</h4>
<p>Their independent, scent-first style can make training different, not impossible.</p>
<h4>&ldquo;Beagles are stubborn because they don&rsquo;t respect you.&rdquo;</h4>
<p>It&rsquo;s usually motivation, distraction, past learning, or unclear communication.</p>
<h4>&ldquo;Always hungry means underfed.&rdquo;</h4>
<p>Food motivation doesn&rsquo;t mean a dog needs more food. Go by body condition and your vet&rsquo;s advice.</p>
<h4>&ldquo;They&rsquo;re small, so short walks are enough.&rdquo;</h4>
<p>Small size doesn&rsquo;t erase their need to move, explore, and sniff.</p>
<h4>&ldquo;Beagles are just naturally overweight.&rdquo;</h4>
<p>They&rsquo;re prone to it, which makes good feeding and activity more important, not less.</p>
<h4>&ldquo;Beagles can&rsquo;t learn recall.&rdquo;</h4>
<p>Recall improves with reward-based training, but scent and chase instincts still call for secure management.</p>
<h4>&ldquo;Beagles are always loud.&rdquo;</h4>
<p>Vocal habits vary by dog and situation.</p>
<h4>&ldquo;All Beagles love other dogs.&rdquo;</h4>
<p>Many do, but preferences differ.</p>
<h4>&ldquo;Beagles must hunt to be happy.&rdquo;</h4>
<p>Tracking, scent games, and exploring give real outlets without hunting live animals.</p>
<h4>&ldquo;A second dog will cure separation anxiety.&rdquo;</h4>
<p>It may help some dogs, but it&rsquo;s no guarantee.</p>
<h4>&ldquo;Every Beagle is tricolor.&rdquo;</h4>
<p>Beagles come in many hound colors and patterns.</p>
<h4>&ldquo;Short hair means no shedding.&rdquo;</h4>
<p>Beagles are moderate shedders.{cite('PetMD', PETMD)}</p>
<h4>&ldquo;Pocket Beagles are their own breed.&rdquo;</h4>
<p>The AKC recognizes two height varieties and no separate Pocket Beagle.</p>
<h4>&ldquo;A fenced yard means they can always roam alone.&rdquo;</h4>
<p>Digging, climbing, open gates, and hazards still call for supervision.</p>
<h4>&ldquo;More exercise fixes everything.&rdquo;</h4>
<p>Anxiety, discomfort, learned habits, too little mental enrichment, or the environment may be the real cause.</p>
""",
                },
            ],
        },
        {
            "id": "essentials",
            "title": "Enrichment essentials",
            "intro": "Helpful things to have on hand, what each one is for, and how to use it safely. We don&rsquo;t sell or endorse specific products. Choose sizes that suit your dog and supervise anything new.",
            "items": [
                {"id": "snuffle-mats", "q": "Snuffle mats", "body": "<p>Food searching by scent. Supervise dogs that chew fabric.</p>"},
                {"id": "scent-kits", "q": "Scent-work kits", "body": "<p>Structured searching and scent discrimination. Use dog-safe scents only.</p>"},
                {"id": "puzzle-feeders", "q": "Puzzle feeders", "body": "<p>Problem-solving at mealtime. Start easy.</p>"},
                {"id": "slow-feeders", "q": "Slow feeders", "body": "<p>May slow down fast eaters. Ask your vet if it suits your dog.</p>"},
                {"id": "treat-toys", "q": "Treat-dispensing toys", "body": "<p>Controlled food enrichment. Count the food in their daily total.</p>"},
                {"id": "chew-toys", "q": "Durable chew toys", "body": "<p>Safe outlets for chewing. Choose sizes too big to swallow and remove broken pieces.</p>"},
                {"id": "long-lines", "q": "Long training leads", "body": "<p>More room to sniff in suitable places. Attach to a harness, not a collar, and watch for tangles.</p>"},
                {"id": "harnesses", "q": "Properly fitted walking harnesses", "body": "<p>Comfortable, secure walks. Recheck the fit as your dog grows or changes weight.</p>"},
                {"id": "gps", "q": "GPS dog trackers", "body": "<p>An extra way to find a dog who gets loose. They don&rsquo;t replace fencing, ID tags, a microchip, or supervision.</p>"},
                {"id": "trash", "q": "Secure trash cans", "body": "<p>Locking lids keep scraps and harmful items out of reach.</p>"},
                {"id": "water-bowls", "q": "Portable water bowls", "body": "<p>Hydration on walks and adventures.</p>"},
                {"id": "digging-box", "q": "Dog-safe digging stations", "body": "<p>A sandbox or designated spot that gives diggers a yes.</p>"},
                {"id": "beds", "q": "Supportive dog beds", "body": "<p>A comfortable place to rest and recover.</p>"},
                {"id": "brushes", "q": "Grooming brushes", "body": "<p>A rubber curry or bristle brush handles weekly shedding.</p>"},
                {"id": "pouches", "q": "Reward pouches", "body": "<p>Keep treats handy on walks so you can reward check-ins and recall.</p>"},
            ],
        },
    ],
    "closing_title": "The extraordinary lives inside the ordinary.",
    "closing": [
        "To you, it might be a familiar sidewalk. A patch of grass. A tree you&rsquo;ve walked past a hundred times. A backyard you&rsquo;ve known for years.",
        "But to your Beagle, it can be something entirely different. A collection of new discoveries. A trail waiting to be followed. A world filled with stories you may never notice.",
        "Give their nose something to discover. Give their body opportunities to move. Give them companionship, security, and time to rest. And occasionally, let them choose where the walk takes you, within safe boundaries.",
        "Because understanding your dog sometimes means experiencing the familiar world a little differently.",
        "<strong>Know their nature. Nurture their life.</strong>",
    ],
    "disclaimer": "Breed characteristics describe general tendencies, not guaranteed individual behaviors. Every dog is shaped by genetics, experiences, health, environment, and individual personality. This guide is educational and does not replace individualized veterinary or professional behavioral advice.",
    "sources": [
        ("American Kennel Club: Beagle", AKC),
        ("American Kennel Club: Beagle History", AKC_HIST),
        ("American Kennel Club: Official Standard of the Beagle", AKC_STD),
        ("National Beagle Club of America: Health Statement", NBC),
        ("PetMD: Beagle", PETMD),
        ("VCA Animal Hospitals: Beagle", VCA),
        ("USDA APHIS: Detector Dogs", APHIS),
        ("American Veterinary Society of Animal Behavior: Position Statements", AVSAB),
        ("Kokoci&nacute;ska-Kusiak et al. (2021). Canine Olfaction: Physiology, Behavior, and Possibilities for Practical Applications. Animals", OLF),
        ("Craven et al. (2010). The fluid dynamics of canine olfaction. Journal of the Royal Society Interface", CRAVEN),
        ("Flegel et al. (2021). A retrospective case series of clinical signs in 28 Beagles with Lafora disease. Journal of Veterinary Internal Medicine", LAFORA),
        ("Bader et al. (2010). An ADAMTSL2 founder mutation causes Musladin-Lueke Syndrome in beagle dogs. PLoS One", MLS),
        ("Kuchtey et al. (2011). ADAMTS10 as a candidate gene in a canine model of primary open angle glaucoma. PLoS Genetics", GLAUCOMA),
    ],
}
