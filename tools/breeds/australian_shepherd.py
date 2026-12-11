# Australian Shepherd breed profile.
# Facts checked 2026-12-11:
# - AKC: height 20-23 in (m) / 18-21 in (f); weight 50-65 lb (m) / 40-55 lb (f); life expectancy 12-15 yrs;
#   "a European breed perfected in California by way of Australia"; rodeo and cowboy culture.
# - AKC Miniature American Shepherd: 14-18 in (m) / 13-17 in (f); 20-40 lb.
# - Royal Kennel Club standard: blue merle, black, red merle, red, with or without tan points; eyes brown, blue, amber
#   or combinations incl. flecks and marbling; tail may be naturally bobbed, previously customarily docked;
#   "may show initial reserve".
# - WSU WADDL: MDR1 frequency ~50% in Australian Shepherds; only way to know is testing; MDR1Caddie.
# - Strain et al. 2009 (PMID 19192156): deafness in single merles 2.7% uni + 0.9% bi; double merles 10% uni + 15% bi;
#   no association with eye color.
# - Weissl et al. 2012 (PMID 22182230): idiopathic epilepsy in Aussies often moderate/severe; genetic basis suggested.
# - Mellersh et al. 2009 (PMID 19883468): HSF4 mutation associated with hereditary cataract in Aussies.
# - UC Davis VGL: CEA (NHEJ1) and HSF4 cataract tests; ASHGI: PRA (prcd) in the breed.

AKC = "https://www.akc.org/dog-breeds/australian-shepherd/"
AKC_MAS = "https://www.akc.org/dog-breeds/miniature-american-shepherd/"
RKC = "https://www.royalkennelclub.com/breed-standards/pastoral/australian-shepherd"
WSU = "https://waddl.vetmed.wsu.edu/mdr1-in-dogs/"
STRAIN = "https://pubmed.ncbi.nlm.nih.gov/19192156/"
WEISSL = "https://pubmed.ncbi.nlm.nih.gov/22182230/"
HSF4 = "https://pubmed.ncbi.nlm.nih.gov/19883468/"
VGL_CEA = "https://vgl.ucdavis.edu/test/cea"
ASHGI = "https://www.ashgi.org/"
AVSAB = "https://avsab.org/resources/position-statements/"


def cite(label, url):
    return f'<sup><a href="{url}" rel="noopener">{label}</a></sup>'


BREED = {
    "slug": "australian-shepherd",
    "order": 6,
    "name": "Australian Shepherd",
    "group": "Herding",
    "aliases": ["Aussie"],
    "one_liner": "Driven to move. Eager to engage. Expressive, intelligent, and always interested.",
    "subheadline": "Driven to move. Eager to engage.",
    "intro": "Expressive, intelligent, and always interested in what&rsquo;s happening around them. The Australian Shepherd carries a working heritage shaped by movement, versatility, and partnership. Discover what drives their instincts, captures their attention, and gives their everyday life a sense of purpose.",
    "photo": "australian-shepherd",
    "photo_alt": "Blue merle Australian Shepherd puppy with blue eyes and copper markings, sitting on grass in front of a white house",
    "title": "Understanding Your Australian Shepherd: Instincts, Behavior &amp; Care | aroo",
    "meta_description": "Discover your Australian Shepherd&rsquo;s natural instincts, herding behaviors, intelligence, favorite activities, emotional needs, and ways to give them a fulfilling life.",
    "updated": "2026-12-11",
    "updated_label": "December 11, 2026",
    "glance": [
        ("Official breed name", "Australian Shepherd", None),
        ("Nickname", "Aussie", None),
        ("Breed group", "Herding", None),
        ("Origin", "United States", None),
        ("Original purpose", "Herding and managing livestock", None),
        ("Size", "Medium", None),
        ("Typical weight", "40&ndash;65 pounds", None),
        ("Typical height", "Males 20&ndash;23 in, females 18&ndash;21 in", None),
        ("Typical lifespan", "About 12&ndash;15 years", None),
        ("Coat", "Medium-length, weather-resistant double coat", None),
        ("Recognized colors", "Black, red, blue merle, red merle", None),
        ("Physical activity needs", "High", 3),
        ("Mental stimulation needs", "Very high", 4),
        ("Working drive", "High to very high", 3.5),
        ("Environmental awareness", "Generally high", 3),
        ("Social attachment", "Often strong", 3),
        ("Vocal tendencies", "Moderate to high", 2.5),
        ("Trainability", "Generally high", 3),
        ("Grooming needs", "Moderate to high", 2.5),
        ("Shedding", "Moderate to high", 2.5),
    ],
    "sections": [
        {
            "id": "nature",
            "title": "Who they are",
            "items": [
                {
                    "id": "story",
                    "q": "An American working dog with an Australian name: Australian Shepherd history",
                    "body": f"""
<p>Despite the name, the Australian Shepherd was developed mainly in the western United States. The AKC describes it as a European breed perfected in California by way of Australia.{cite('AKC', AKC)} The exact details of their early ancestry aren&rsquo;t fully documented.</p>
<p>American ranchers valued these dogs for versatility, endurance, and intelligence, and for their ability to handle different kinds of livestock. Instead of doing one narrow job, Aussies became all-purpose ranch dogs:</p>
<ul>
<li>Moving cattle and sheep</li>
<li>Holding livestock boundaries</li>
<li>Responding to their handlers</li>
<li>Working across rough terrain</li>
<li>Staying alert to changes around them</li>
<li>Adapting to different working conditions</li>
</ul>
<p>They later became fixtures of western riding, rodeos, and ranch life, and then canine sports.{cite('AKC', AKC)} Today many are family companions who still carry that heritage: a love of movement, interest in everything around them, and a strong wish to be part of whatever&rsquo;s going on.</p>
""",
                },
                {
                    "id": "instincts",
                    "q": "It&rsquo;s in their nature: Australian Shepherd natural instincts",
                    "body": """
<h4>Herding</h4>
<p>Aussies were developed to influence how livestock move. At home this can look like circling people, following other animals, watching moving things, or trying to direct where everyone goes.</p>
<h4>Movement sensitivity</h4>
<p>Running kids, bikes, wildlife, and moving toys can grab their attention. Give them safe outlets and prevent dangerous chasing.</p>
<h4>Environmental awareness</h4>
<p>Many notice everything: unfamiliar people, sounds, vehicles, animals, or changes in the household routine.</p>
<h4>Alerting</h4>
<p>Ranch work meant staying aware of unfamiliar activity, so some Aussies bark or investigate when something changes. Alerting doesn&rsquo;t mean a dog is aggressive or that it can accurately judge danger. Our <a href="/understand-your-dog/german-shepherd/#protective">German Shepherd guide</a> explains how alertness, fear, and guarding can look alike.</p>
<h4>Human cooperation</h4>
<p>Aussies have a long history of working with people. Many love learning cues, reading gestures, sharing tasks, and getting feedback.</p>
<h4>Independent problem-solving</h4>
<p>Livestock work sometimes meant making decisions without instructions. Some Aussies show real initiative and persistence when figuring things out.</p>
<h4>Physical coordination</h4>
<p>Their work favored agility, balance, quick movement, and endurance, so controlled movement games can be especially engaging.</p>
<h4>Social attachment</h4>
<p>Many form strong bonds and prefer to stay close, watch what you&rsquo;re doing, and join in whenever they can.</p>
<h4>Task-oriented engagement</h4>
<p>Many enjoy activities with a clear purpose and a rewarding finish. Even simple everyday tasks count.</p>
<p><em>These are common breed tendencies, not guaranteed behaviors. Your dog may show some, all, or very few of them.</em></p>
""",
                },
                {
                    "id": "talents",
                    "q": "What they were made to do",
                    "body": """
<p>Australian Shepherds are often well suited to:</p>
<ul>
<li>Livestock herding</li>
<li>Agility, obedience, and rally</li>
<li>Disc sports and flyball</li>
<li>Trick training and canine freestyle</li>
<li>Scent work and tracking</li>
<li>Controlled retrieving</li>
<li>Learning complex cues</li>
<li>Outdoor exploring</li>
<li>Cooperative problem-solving</li>
<li>Structured working activities</li>
</ul>
<p>Specialized activities depend on the individual dog&rsquo;s suitability, health, training, and conditioning. And you don&rsquo;t need a ranch, livestock, or competitive goals to give an Aussie a meaningful life. Learning a new cue, finding a hidden toy, or exploring a new trail all count.</p>
""",
                },
            ],
        },
        {
            "id": "herding",
            "title": "Not just chasing. Directing movement.",
            "intro": "Australian Shepherds and Border Collies are both herding breeds, but their traditional styles can differ. Border Collies are known for an intense gaze, controlled stalking, and gathering livestock. Aussies are traditionally described as versatile, upright workers that may use body position, movement, barking, and other strategies to manage stock. Individual dogs vary.",
            "feature": "They were bred to help manage movement. Part of understanding them is teaching them that not everything needs to be managed.",
            "items": [
                {
                    "id": "herding-at-home",
                    "q": "How Australian Shepherd herding instincts may show up at home",
                    "body": """
<ul>
<li>Circling family members</li>
<li>Trying to gather children together</li>
<li>Following other pets around</li>
<li>Barking at moving things</li>
<li>Nipping at heels</li>
<li>Getting excited when people run</li>
<li>Watching doors and exits</li>
<li>Trying to control where other animals go</li>
</ul>
<p>These behaviors aren&rsquo;t always about herding. Excitement, fear, frustration, play, and learned habits can look very similar.</p>
""",
                },
                {
                    "id": "herding-outlets",
                    "q": "Healthier outlets",
                    "body": """
<ul>
<li>Structured herding-ball play</li>
<li>Controlled retrieving</li>
<li>Reward-based movement games</li>
<li>Supervised agility</li>
<li>Scent-based problem-solving</li>
<li>Practicing calmly looking away from moving things</li>
<li>Professional livestock-herding lessons, where appropriate</li>
</ul>
<p>Prevent chasing and nipping of children or other animals with supervision, management (gates, leashes, separate spaces), and reward-based training.</p>
""",
                },
            ],
        },
        {
            "id": "velcro",
            "title": "Wherever you go, there they are",
            "intro": "Why are Australian Shepherds called Velcro dogs? Many choose to stay close to their people. That may reflect their cooperative working heritage, social preferences, learned routines, and anticipation of doing things together.",
            "defs_label": "Attachment vs. distress",
            "defs": [
                ("Healthy attachment may look like", "Enjoying time together, staying relaxed near you, resting comfortably in another room, entertaining themselves, and coping with reasonable time alone."),
                ("Separation-related distress may look like", "Persistent barking or howling when alone, pacing or heavy panting, destruction near doors, escape attempts, not settling, refusing food, or real distress when you pick up your keys."),
            ],
            "feature": "A strong connection doesn&rsquo;t mean they need to be beside you every moment. It means they can feel secure, whether you&rsquo;re together or apart.",
            "items": [
                {
                    "id": "velcro-examples",
                    "q": "Common Velcro-dog moments",
                    "body": """
<ul>
<li>Following you from room to room</li>
<li>Resting nearby while you work</li>
<li>Watching your every move</li>
<li>Getting excited when shoes or coats come out</li>
<li>Waiting outside the bathroom door</li>
<li>Sleeping close to their people</li>
<li>Bringing toys to start a game</li>
</ul>
<p>Enjoying your company isn&rsquo;t the same as separation anxiety. Build independence gradually with predictable routines, enrichment they can do alone, and a comfortable place to rest. Significant separation distress should be assessed by your veterinarian or a qualified behavior professional.</p>
""",
                },
            ],
        },
        {
            "id": "intelligence",
            "title": "A quick mind needs thoughtful communication",
            "intro": "Aussies are often quick, responsive learners. That&rsquo;s an advantage in training, but it doesn&rsquo;t mean they automatically understand what we want.",
            "feature": "An intelligent dog doesn&rsquo;t need a more demanding owner. They need an owner who communicates thoughtfully.",
            "items": [
                {
                    "id": "how-they-learn",
                    "q": "How a smart dog learns",
                    "body": """
<h4>They learn what works</h4>
<p>Dogs repeat what pays off. An Aussie may quickly learn that barking gets attention, bringing a toy starts a game, or pulling on the leash gets them to the good smells.</p>
<h4>They notice patterns</h4>
<p>Many pick up household routines, gestures, sounds, and sequences fast.</p>
<h4>They may jump ahead</h4>
<p>An eager dog may offer a familiar behavior before you ask. That&rsquo;s usually anticipation or past reward, not defiance.</p>
<h4>They benefit from clarity</h4>
<ul>
<li>Consistent cues</li>
<li>Achievable goals</li>
<li>Rewards they actually value</li>
<li>Short sessions</li>
<li>Patient communication</li>
<li>Safe chances to make choices</li>
<li>Comfortable breaks</li>
</ul>
<h4>They need room to make mistakes</h4>
<p>Learning shouldn&rsquo;t depend on intimidation or fear. Build confidence with gradual challenges and positive experiences.</p>
""",
                },
            ],
        },
        {
            "id": "happy",
            "title": "Life is better when they&rsquo;re part of it",
            "items": [
                {
                    "id": "what-they-love",
                    "q": "What makes Australian Shepherds happy",
                    "body": """
<p>What do Australian Shepherds love? Many enjoy:</p>
<h4>Having something to do</h4>
<p>Activities with a clear purpose and a rewarding outcome.</p>
<h4>Learning something new</h4>
<p>Short, positive training sessions that use their brains.</p>
<h4>Being included</h4>
<p>Joining in household life alongside their people.</p>
<h4>Exploring outdoors</h4>
<p>Trails, fields, secure yards, and relaxed walks.</p>
<h4>Solving problems</h4>
<p>Hidden-object games, puzzles, and achievable challenges.</p>
<h4>Interactive play</h4>
<p>Structured retrieving, tug, and other cooperative games.</p>
<h4>Variety</h4>
<p>Rotating activities keeps things interesting without constantly turning up the intensity.</p>
<h4>Knowing what to expect</h4>
<p>Predictable routines and consistent communication help them feel secure.</p>
<h4>Making their own discoveries</h4>
<p>Safe chances to sniff, investigate, and choose build confidence and independence.</p>
<h4>Permission to rest</h4>
<p>Even driven working dogs need quiet moments, uninterrupted sleep, and real downtime.</p>
""",
                },
                {
                    "id": "frustrations",
                    "q": "What they may struggle with",
                    "body": """
<h4>Not enough meaningful engagement</h4>
<p>Some struggle when their physical and mental needs go unmet day after day.</p>
<h4>Constant repetition</h4>
<p>The same activity with no variety can lose its appeal.</p>
<h4>Too much stimulation</h4>
<p>Constant movement, loud noise, busy windows, and repeated exciting triggers can keep them wound up.</p>
<h4>Unclear communication</h4>
<p>Inconsistent expectations create frustration, especially while learning.</p>
<h4>Harsh training</h4>
<p>Punishment and intimidation can increase fear, avoidance, and confusion.{cite}</p>
<h4>Forced greetings</h4>
<p>Some Aussies are naturally reserved with strangers. Respect that instead of expecting enthusiasm.</p>
<h4>Long periods alone</h4>
<p>Some become distressed when separated from their people.</p>
<h4>Unmet movement instincts</h4>
<p>Without outlets, some try to chase or control people, animals, or vehicles.</p>
<h4>No chance to decompress</h4>
<p>Constant training, play, or anticipation can make it hard to settle.</p>
<h4>Overwhelming places</h4>
<p>Crowds, unfamiliar dogs, and unpredictable movement can be uncomfortable for some.</p>
<p><em>Frustration doesn&rsquo;t always mean a dog needs more exercise. Sometimes the answer is less stimulation, a quieter environment, more rest, or professional behavior support.</em></p>
""".replace("{cite}", cite("AVSAB", AVSAB)),
                },
                {
                    "id": "signs",
                    "q": "What a fulfilled Aussie may look like",
                    "body": """
<p>A content Australian Shepherd may show:</p>
<ul>
<li>Relaxed body posture</li>
<li>Healthy curiosity</li>
<li>Enjoyment of appropriate activities</li>
<li>Willingness to learn and explore</li>
<li>Comfortable time with familiar people</li>
<li>The ability to engage and then disengage</li>
<li>Resting comfortably on their own</li>
<li>Recovering easily after excitement</li>
<li>Normal eating and sleeping</li>
<li>Confidence in familiar places</li>
<li>Interest in shared activities without constant demands</li>
</ul>
<h4>Possible signs of stress or unmet needs</h4>
<ul>
<li>Persistent pacing</li>
<li>Excessive barking</li>
<li>Repetitive spinning</li>
<li>Compulsive chasing</li>
<li>Destructive chewing</li>
<li>Trouble settling</li>
<li>Repeated nipping</li>
<li>Constant scanning of the environment</li>
<li>Escalating reactions to movement</li>
<li>Distress when left alone</li>
<li>Nonstop attention-seeking</li>
<li>Withdrawal or avoidance</li>
<li>Sudden changes in behavior</li>
</ul>
<p>These can also reflect pain, illness, anxiety, or stress at home. See your veterinarian for persistent or sudden changes. Significant fear, aggression, compulsive behavior, or separation distress may need a qualified behavior professional.</p>
""",
                },
            ],
        },
        {
            "id": "behavior",
            "title": "What is your Aussie telling you?",
            "intro": "Common Australian Shepherd behavior, what may be behind it, and how to help. These are possible explanations, not diagnoses.",
            "items": [
                {"id": "follow", "q": "Why does my Australian Shepherd follow me everywhere?",
                 "body": "<p>They may enjoy your company, expect an activity, or have learned that staying close pays off. Ongoing distress when you&rsquo;re apart may mean they need more support.</p>"},
                {"id": "herd-kids", "q": "Why does my Australian Shepherd herd my children?",
                 "body": "<p>Running and unpredictable movement can trigger herding tendencies, excitement, or chasing. Supervise closely, prevent chasing and nipping, and teach safer alternatives.</p>"},
                {"id": "nip-heels", "q": "Why does my Australian Shepherd nip at heels?",
                 "body": "<p>Nipping may come from herding behavior, excitement, frustration, or habit. Redirect to appropriate activities and use reward-based training.</p>"},
                {"id": "bark", "q": "Why does my Australian Shepherd bark so much?",
                 "body": "<p>Barking can signal excitement, alertness, frustration, fear, anticipation, or a bid for attention. Look at what&rsquo;s happening around them instead of treating all barking the same.</p>"},
                {"id": "stare", "q": "Why does my Australian Shepherd stare at me?",
                 "body": "<p>They may be waiting for a cue, asking for interaction, or watching for signs that something fun is about to happen.</p>"},
                {"id": "spin", "q": "Why does my Australian Shepherd spin in circles?",
                 "body": "<p>Circling can happen with excitement, play, anticipation, or herding-style activity. Frequent, repetitive spinning that&rsquo;s hard to interrupt should be checked by a vet or behavior professional.</p>"},
                {"id": "cars", "q": "Why does my Australian Shepherd chase cars?",
                 "body": "<p>Moving vehicles can trigger pursuit, frustration, or movement instincts. Use secure fencing and leashes so they can&rsquo;t reach traffic, and get professional help if needed.</p>"},
                {"id": "strangers", "q": "Why does my Australian Shepherd seem suspicious of strangers?",
                 "body": f"<p>The breed standard notes Aussies may show initial reserve.{cite('RKC', RKC)} Fear, past experiences, limited socialization, and the setting can also play a part. Don&rsquo;t force greetings.</p>"},
                {"id": "wiggle", "q": "Why does my Australian Shepherd wiggle their whole body?",
                 "body": "<p>Loose, full-body wiggles often go with excitement and happy greetings. Dogs with naturally bobbed or docked tails may show it more through their hindquarters. Read the whole dog, not just one movement.</p>"},
                {"id": "toys", "q": "Why does my Australian Shepherd constantly bring me toys?",
                 "body": "<p>They may be asking for interaction or a rewarding game. Offer structured play, and also encourage comfortable downtime.</p>"},
                {"id": "bored", "q": "Why does my Australian Shepherd get bored so easily?",
                 "body": "<p>Some dogs love frequent chances to investigate, learn, and solve problems. Add variety with scent games, short training sessions, and safe exploring.</p>"},
                {"id": "watch", "q": "Why does my Australian Shepherd watch everything?",
                 "body": "<p>It may reflect working heritage, curiosity, habit, or anxiety. Constant scanning and trouble looking away can mean the dog needs support.</p>"},
                {"id": "head-tilt", "q": "Why does my Australian Shepherd tilt their head?",
                 "body": "<p>Head tilts often happen when they&rsquo;re focused on an unfamiliar sound or on you. A persistent or unusual tilt needs a vet visit.</p>"},
                {"id": "dig", "q": "Why does my Australian Shepherd dig holes?",
                 "body": "<p>Digging can be about exploring, cooling off, interesting smells, boredom, or plain fun. A designated digging spot can help.</p>"},
                {"id": "zoomies", "q": "Why does my Australian Shepherd get the zoomies?",
                 "body": "<p>Bursts of running often come with excitement, play, or a change of activity. Give them safe space and good footing.</p>"},
                {"id": "runners", "q": "Why does my Australian Shepherd react to bikes or runners?",
                 "body": "<p>Fast movement can trigger excitement, pursuit, herding behavior, fear, or frustration. Keep a comfortable distance and reward calm alternatives.</p>"},
                {"id": "other-dogs", "q": "Why does my Australian Shepherd try to control my other dogs?",
                 "body": "<p>Some dogs try to influence movement during play. It can also be frustration, over-arousal, or rude play. Supervise, and step in when the other animal seems uncomfortable.</p>"},
                {"id": "chew", "q": "Why does my Australian Shepherd chew everything?",
                 "body": "<p>Teething, oral exploration, stress, too little enrichment, or habit can all contribute. Offer suitable alternatives and look into persistent destructive chewing.</p>"},
                {"id": "relax", "q": "Why does my Australian Shepherd struggle to relax?",
                 "body": "<p>They may be overstimulated, anxious, used to constant interaction, waiting for activity, or uncomfortable. Predictable routines, less stimulation, and rewarding calm behavior can help.</p>"},
                {"id": "lick", "q": "Why does my Australian Shepherd lick me?",
                 "body": "<p>Licking can be social, exploratory, attention-seeking, excited, or a sign of stress. It doesn&rsquo;t always mean affection.</p>"},
            ],
        },
        {
            "id": "needs",
            "title": "A mind, a body, and a sense of belonging",
            "intro": "Their three essential needs: physical, mental, and emotional.",
            "feature": "The goal isn&rsquo;t to keep their mind busy every second of the day. It&rsquo;s to give them a life where they can work, play, connect, and rest in balance.",
            "items": [
                {
                    "id": "physical",
                    "q": "Physical fulfillment",
                    "body": """
<p><strong>Give their body opportunities to move.</strong> Australian Shepherd exercise needs are generally high. Consider:</p>
<ul>
<li>Daily walks</li>
<li>Hiking</li>
<li>Secure outdoor exploring</li>
<li>Controlled retrieving</li>
<li>Supervised herding-ball play</li>
<li>Age-appropriate agility</li>
<li>Structured dog sports</li>
<li>Interactive backyard games</li>
</ul>
<p>Adjust to age, health, fitness, weather, and preference. Avoid lots of repetitive jumping, sharp turns, and strenuous exercise while they&rsquo;re still growing.</p>
""",
                },
                {
                    "id": "mental",
                    "q": "Mental fulfillment",
                    "body": """
<p><strong>Give their mind opportunities to work.</strong> Australian Shepherd mental stimulation can include:</p>
<ul>
<li>Learning new cues</li>
<li>Hidden-object searches and scent trails</li>
<li>Food puzzles</li>
<li>Learning toys by name</li>
<li>Household tasks</li>
<li>Cooperative problem-solving</li>
<li>Structured movement games</li>
<li>Safe exploring</li>
<li>Relaxation practice</li>
</ul>
<p>Mental enrichment doesn&rsquo;t need to be complicated or physically demanding.</p>
""",
                },
                {
                    "id": "emotional",
                    "q": "Emotional fulfillment",
                    "body": """
<p><strong>Give them the security to settle.</strong> Support their well-being with:</p>
<ul>
<li>Predictable routines</li>
<li>Meaningful companionship</li>
<li>Reward-based training</li>
<li>Respect for their boundaries</li>
<li>Comfortable resting spaces</li>
<li>Gradual independence training</li>
<li>Positive social experiences</li>
<li>Managing what they can see and hear</li>
<li>Enough sleep and uninterrupted downtime</li>
</ul>
""",
                },
            ],
        },
        {
            "id": "activities",
            "title": "Give their instincts something meaningful to do",
            "intro": "Australian Shepherd enrichment activities to try, with what each one engages.",
            "items": [
                {"id": "herding-ball", "q": "The herding ball",
                 "body": "<p>Introduce a large, dog-safe herding ball in a secure outdoor space. Keep it controlled and take breaks.</p><p><strong>Engages:</strong> movement instincts, coordination, and problem-solving.</p>"},
                {"id": "agility", "q": "The backyard agility course",
                 "body": "<p>Set up simple, low-impact obstacles with stable, dog-safe equipment suited to their age and build.</p><p><strong>Engages:</strong> coordination, concentration, and cooperation.</p>"},
                {"id": "hidden-toy", "q": "Find the hidden toy",
                 "body": "<p>Hide a favorite toy somewhere reachable and encourage them to find it.</p><p><strong>Engages:</strong> scenting, persistence, and independent problem-solving.</p>"},
                {"id": "trick", "q": "Learn a new trick",
                 "body": "<p>Teach simple behaviors in short, rewarding sessions.</p><p><strong>Engages:</strong> learning, communication, and confidence.</p>"},
                {"id": "basket", "q": "The toy basket challenge",
                 "body": "<p>Teach your Aussie to collect toys and drop them in a basket.</p><p><strong>Engages:</strong> task completion, retrieving, and cooperation.</p>"},
                {"id": "object-id", "q": "Object identification",
                 "body": "<p>Teach names for different toys, then ask for one by name.</p><p><strong>Engages:</strong> memory and discrimination.</p>"},
                {"id": "scent-trail", "q": "The scent trail",
                 "body": "<p>Lay a short trail with part of their regular food in a clean, secure spot.</p><p><strong>Engages:</strong> searching, concentration, and exploration.</p>"},
                {"id": "find-person", "q": "Find your person",
                 "body": "<p>Have a familiar person hide somewhere safe, then encourage your dog to find them.</p><p><strong>Engages:</strong> scenting, recall, and connection.</p>"},
                {"id": "disc", "q": "Controlled disc play",
                 "body": "<p>For physically mature, healthy dogs, use a canine disc for controlled, low-impact retrieving. Avoid repeated high jumps, twisting catches, and slippery or hard ground.</p><p><strong>Engages:</strong> movement, coordination, and cooperation.</p>"},
                {"id": "sniffari", "q": "The neighborhood sniffari",
                 "body": "<p>Take a relaxed walk where sniffing matters more than getting anywhere.</p><p><strong>Engages:</strong> curiosity and environmental exploration.</p>"},
                {"id": "confidence", "q": "The confidence course",
                 "body": "<p>Introduce unfamiliar but safe objects, textures, or surfaces at your dog&rsquo;s own pace. Never force it.</p><p><strong>Engages:</strong> exploration, problem-solving, and confidence.</p>"},
                {"id": "directional", "q": "Directional games",
                 "body": "<p>Use rewards to teach your dog to go to a particular object or spot, like &ldquo;go to the cone.&rdquo;</p><p><strong>Engages:</strong> spatial awareness, communication, and cooperation.</p>"},
                {"id": "tug", "q": "Structured tug",
                 "body": "<p>Use a suitable tug toy, with a release cue, regular pauses, and calm transitions.</p><p><strong>Engages:</strong> physical play and impulse control.</p>"},
                {"id": "settle", "q": "The settle station",
                 "body": "<p>Set up a comfortable mat or bed and reward your dog for choosing to relax there.</p><p><strong>Engages:</strong> emotional regulation and independent rest.</p>"},
                {"id": "observation", "q": "Quiet observation",
                 "body": "<p>Spend time somewhere comfortable where your dog can watch the world from a distance without getting overwhelmed.</p><p><strong>Engages:</strong> environmental confidence and the ability to disengage.</p>"},
                {
                    "id": "day",
                    "q": "A day in their life: purposeful mornings, peaceful evenings",
                    "body": """
<h4>Morning</h4>
<ul><li>Outdoor walk with time to sniff</li><li>Breakfast</li><li>Short reward-based training session</li></ul>
<h4>Midday</h4>
<ul><li>Uninterrupted rest</li><li>Bathroom break</li><li>Independent enrichment or a scent game</li></ul>
<h4>Afternoon</h4>
<ul><li>Outdoor exploring or structured activity</li><li>Brief cooperative training challenge</li><li>Recovery time and fresh water</li></ul>
<h4>Evening</h4>
<ul><li>Dinner</li><li>Calm family time</li><li>Gentle enrichment or relaxation practice</li><li>Final bathroom break</li><li>Comfortable, uninterrupted rest</li></ul>
<p><em>An example, not an exercise prescription. A puppy, a working adult, a companion dog, and a senior Aussie can have very different needs.</em></p>
""",
                },
            ],
        },
        {
            "id": "coat",
            "title": "One breed. Four remarkable colors.",
            "intro": f"Australian Shepherd coat colors: the breed standard recognizes blue merle, black, red merle, and red, each with or without white markings and copper (tan) points.{cite('Breed standard', RKC)} Not every Aussie is merle.",
            "swatches_label": "Recognized colors",
            "swatches": [
                ("blue-merle", "Blue merle", "A marbled coat mixing black patches with lighter gray. May include white markings and copper points."),
                ("red-merle", "Red merle", "A marbled coat mixing red or liver patches with lighter areas. May include white markings and copper points."),
                ("black", "Black", "A mostly black coat that may have white markings and copper points. With all three, it&rsquo;s called a black tri."),
                ("red", "Red", "A mostly red or liver coat that may have white markings and copper points. With all three, it&rsquo;s called a red tri."),
            ],
            "items": [
                {
                    "id": "eyes",
                    "q": "Their expressive eyes",
                    "body": f"""
<p>Aussie eyes can be brown, blue, or amber, two different colors, or flecked and marbled with more than one color in the same eye.{cite('Breed standard', RKC)}</p>
<p>Eye color on its own doesn&rsquo;t indicate a vision or hearing problem; one study of merle dogs found no link between eye color and deafness.{cite('Research', STRAIN)} And neither coat color nor eye color says anything about intelligence, temperament, loyalty, or trainability.</p>
""",
                },
                {
                    "id": "tails",
                    "q": "Understanding their tails",
                    "body": f"""
<p>Not every Aussie is born without a tail. Some have naturally bobbed tails, some have full-length tails, and some have tails that were surgically docked, a practice the breed standard describes as previously customary.{cite('Breed standard', RKC)}</p>
""",
                },
            ],
        },
        {
            "id": "merle",
            "title": "Beauty with an important biological story",
            "intro": "Understanding merle genetics. The merle pattern comes from a genetic variant that affects how pigment is distributed, producing the marbled coat. It&rsquo;s more complex than a simple color chart: there are several forms of the variant, and outcomes depend on which ones a dog inherits.",
            "science": {
                "label": "The research",
                "body": "<p>In a 2009 study of 153 merle dogs tested for hearing, about 3.6% of single merles (one merle copy) had some deafness. Among double merles (two copies), 25% did: 10% in one ear and 15% in both.</p>",
                "refs": [("Strain et al., Journal of Veterinary Internal Medicine, 2009", STRAIN)],
            },
            "feature": "Their appearance may capture our attention. Understanding their health is part of caring for the dog behind the coat.",
            "items": [
                {
                    "id": "double-merle",
                    "q": "What is a double merle Australian Shepherd?",
                    "body": f"""
<p>A dog that inherits merle variants from both parents (a &ldquo;double merle&rdquo;) has a higher risk of congenital hearing and eye problems,{cite('Research', STRAIN)} including:</p>
<ul>
<li>Partial or complete deafness</li>
<li>Abnormally developed eyes</li>
<li>Reduced vision or blindness</li>
<li>Other congenital eye abnormalities</li>
</ul>
<p>Not every double merle is deaf or blind, and the merle pattern itself doesn&rsquo;t mean a dog has health problems. You also can&rsquo;t tell a dog&rsquo;s genetic status just from how much white is in the coat. A DNA test is the reliable way to know.</p>
""",
                },
                {
                    "id": "responsible-breeding",
                    "q": "Responsible breeding",
                    "body": """
<p>Breeding two merle dogs together can produce puppies at higher risk of serious hearing and vision impairments. Decisions about merle breeding should be guided by genetic testing, health screening, and qualified advice.</p>
""",
                },
                {
                    "id": "sensory",
                    "q": "Living with a deaf or visually impaired Aussie",
                    "body": """
<p>Dogs with hearing or vision loss can live full, happy lives. Helpful adaptations include:</p>
<ul>
<li>Hand signals or touch cues</li>
<li>A predictable home layout</li>
<li>Secure outdoor spaces</li>
<li>Training tailored to the individual</li>
<li>Guidance from your veterinarian and a behavior professional</li>
<li>Enrichment adapted to their abilities, like scent games</li>
</ul>
""",
                },
            ],
        },
        {
            "id": "mdr1",
            "title": "The MDR1 gene: what every Aussie owner should know",
            "intro": "Some Australian Shepherds carry a mutation in the ABCB1 gene, long known as MDR1. The gene helps make a transport protein that keeps certain drugs from building up in sensitive tissues, including the brain. Dogs with the mutation can have serious reactions to certain medications or doses.",
            "science": {
                "label": "By the numbers",
                "body": "<p>Washington State University, where the canine MDR1 mutation was discovered, estimates that about 50% of Australian Shepherds carry it. The only way to know whether your dog does is a DNA test. You can&rsquo;t tell from appearance, behavior, or coat color.</p>",
                "refs": [("Washington State University: MDR1 in Dogs", WSU)],
            },
            "feature": "Understanding your dog&rsquo;s genetics can help you and your veterinarian make better-informed decisions throughout their life.",
            "items": [
                {
                    "id": "mdr1-why",
                    "q": "Why the Australian Shepherd MDR1 gene matters",
                    "body": f"""
<p>An affected dog may need different medications, different doses, or closer monitoring. Some drugs are fine at one dose and risky at another, which is why there&rsquo;s no simple &ldquo;never give&rdquo; list. WSU keeps a peer-reviewed list of problem medications and offers dosing guidance for veterinarians.{cite('WSU', WSU)}</p>
<p><strong>Never stop a prescribed medication or parasite preventive on your own.</strong> Talk to your veterinarian first.</p>
""",
                },
                {
                    "id": "mdr1-steps",
                    "q": "What you can do",
                    "body": """
<ul>
<li>Ask your veterinarian about MDR1 testing.</li>
<li>Keep a copy of your dog&rsquo;s results.</li>
<li>Tell every veterinary professional who treats your dog.</li>
<li>Check new medications with your vet before giving them.</li>
<li>Add the result to your dog&rsquo;s emergency records.</li>
</ul>
""",
                },
            ],
        },
        {
            "id": "compare",
            "title": "Similar heritage. Different expressions.",
            "intro": "How the Aussie compares with two breeds it&rsquo;s often confused with. These are traditional tendencies, not scientific rankings, and individual dogs vary a lot within every breed.",
            "tables": [
                {
                    "label": "Australian Shepherd vs. Border Collie",
                    "cols": ["", "Australian Shepherd", "Border Collie"],
                    "rows": [
                        ["Developed in", "Western United States", "Borderlands of Scotland and England"],
                        ["Traditional purpose", "Versatile livestock and ranch work", "Gathering and directing livestock"],
                        ["Herding style", "More upright, often using body movement and position", "Known for stalking and an intense gaze"],
                        ["Physical activity needs", "High", "High to very high"],
                        ["Mental engagement needs", "High", "High to very high"],
                        ["Environmental awareness", "Often pronounced", "Often highly tuned to movement"],
                        ["Alert barking", "Can be prominent in some dogs", "Varies widely"],
                        ["Human cooperation", "Often strong", "Often strong"],
                        ["With strangers", "May be reserved", "Varies widely"],
                    ],
                    "note": "Neither breed is automatically smarter, more affectionate, more obedient, or better for families.",
                    "link": ("Understand the Border Collie", "/understand-your-dog/border-collie/"),
                },
                {
                    "label": "Australian Shepherd vs. Miniature American Shepherd",
                    "cols": ["", "Australian Shepherd", "Miniature American Shepherd"],
                    "rows": [
                        ["Size", "Medium", "Small"],
                        ["Typical height", "18&ndash;23 inches, by sex", "13&ndash;18 inches, by sex"],
                        ["Typical weight", "40&ndash;65 pounds", "20&ndash;40 pounds"],
                        ["Breed standard", "Its own", "Its own, recognized separately"],
                        ["Energy and drive", "High", "Often similar interest in movement, learning, and cooperation"],
                    ],
                    "note": f"The Miniature American Shepherd developed from smaller Australian Shepherd-type dogs.{cite('AKC', AKC_MAS)} &ldquo;Mini Aussie&rdquo; is an informal label that doesn&rsquo;t always mean a registered Miniature American Shepherd. A smaller dog doesn&rsquo;t automatically need less exercise, mental stimulation, or training.",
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
                    "q": "A little room to discover. A lot of room to be themselves.",
                    "body": """
<p>For an Australian Shepherd, the backyard can be a place to move, investigate, learn, play, and decompress. Australian Shepherd backyard enrichment ideas:</p>
<h4>Secure boundaries</h4>
<p>Good fencing and secure gates to prevent escapes and dangerous chasing.</p>
<h4>Open space to move</h4>
<p>A clear area for supervised play and controlled activity.</p>
<h4>Herding-based enrichment</h4>
<p>A suitable herding ball or structured movement games.</p>
<h4>Learning stations</h4>
<p>Simple spots for training, toy searches, and low-impact agility.</p>
<h4>Scent exploration</h4>
<p>Dog-safe plants, hidden toys, and supervised scent games.</p>
<h4>Fewer visual triggers</h4>
<p>If passing people, cars, or animals upset your dog, consider privacy barriers.</p>
<h4>A quiet resting area</h4>
<p>A comfortable, shaded place to recover and switch off.</p>
<h4>Fresh drinking water</h4>
<p>Clean water whenever they&rsquo;re outside.</p>
<h4>Clean grass</h4>
<p>Regular removal of dog waste and other hazards.</p>
<h4>Time together</h4>
<p>Spend time outside with them rather than expecting the yard alone to meet their needs.</p>
<p><strong>Their backyard doesn&rsquo;t need to be a ranch. It just needs to offer safe opportunities for movement, discovery, connection, and rest.</strong></p>
<h4>More discovery. Less mess.</h4>
<p>aroo keeps yards clean so dogs and their people can spend more time learning, playing, and enjoying life together. <a href="/#services">Explore our cleanup services</a>.</p>
""",
                },
                {
                    "id": "health",
                    "q": "Supporting a lifetime of movement: health and everyday care",
                    "body": f"""
<h4>Hip and elbow health</h4>
<p>Like many active medium and large breeds, Aussies can be affected by hip and elbow dysplasia. Ask your veterinarian about age-appropriate exercise, healthy weight, and screening.</p>
<h4>Eye health</h4>
<p>The breed can inherit several eye conditions, including:</p>
<ul>
<li>Hereditary cataracts, linked in part to a known gene variant{cite('Research', HSF4)}</li>
<li>Collie eye anomaly{cite('UC Davis', VGL_CEA)}</li>
<li>Progressive retinal atrophy{cite('ASHGI', ASHGI)}</li>
</ul>
<p>DNA tests exist for some of these, but they don&rsquo;t catch every case, so regular exams by a veterinary ophthalmologist still matter.</p>
<h4>Epilepsy</h4>
<p>Idiopathic epilepsy occurs in the breed and appears to have a genetic basis. In one study, many affected Aussies had moderate to severe cases.{cite('Research', WEISSL)} Any possible seizure needs a vet visit. <strong>A seizure lasting more than a few minutes, repeated seizures, or not recovering normally is an emergency.</strong> In Topeka or Lawrence, see our <a href="/guides/emergency-vet-topeka/">Topeka</a> and <a href="/guides/emergency-vet-lawrence/">Lawrence</a> emergency vet guides.</p>
<h4>Multidrug sensitivity</h4>
<p>Ask your veterinarian about MDR1 testing. See <a href="#mdr1">the MDR1 section</a> above.</p>
<h4>Hearing and vision</h4>
<p>Some merle genetic combinations raise the risk of congenital hearing and vision problems. See <a href="#merle">merle genetics</a> above.</p>
<h4>Coat care</h4>
<p>The medium-length double coat needs regular brushing. Watch for tangles and mats behind the ears, around the neck, and on the hindquarters.</p>
<h4>Seasonal shedding</h4>
<p>Expect heavier shedding when the coat changes with the seasons. Regular grooming helps.</p>
<h4>Healthy weight</h4>
<p>An athletic-looking dog can still be overweight or out of condition. Check body condition with your vet.</p>
<h4>Dental care</h4>
<p>Follow your veterinarian&rsquo;s advice on dental care and checkups.</p>
<h4>Temperature</h4>
<p>Adjust outdoor activity for heat, humidity, fitness, and tolerance. Provide shade, water, and breaks.</p>
<h4>Age-appropriate activity</h4>
<p>Puppies, adults, and seniors have different abilities. Ask your veterinarian what&rsquo;s right for your dog.</p>
""",
                },
                {
                    "id": "life-stages",
                    "q": "Curiosity at every age",
                    "body": """
<h4>Puppyhood</h4>
<p>Aussie puppies are building coordination, social skills, confidence, and an understanding of their world. Focus on:</p>
<ul><li>Positive, gradual socialization</li><li>Safe exposure to movement and sounds</li><li>Reward-based training</li><li>Appropriate chewing outlets</li><li>Gentle handling</li><li>Learning to rest on their own</li><li>Age-appropriate exercise</li><li>Plenty of uninterrupted sleep</li></ul>
<p>Don&rsquo;t overwhelm puppies with too much training or activity.</p>
<h4>Adolescence</h4>
<p>Young Aussies may change in confidence and get more interested in their surroundings, more enthusiastic, and more impulsive. Work on:</p>
<ul><li>Recall</li><li>Loose-leash walking</li><li>Appropriate social experiences</li><li>Looking away from movement</li><li>Calm observation</li><li>Positive independence training</li><li>Consistent communication</li><li>Learning to settle</li></ul>
<p>Adolescent behavior doesn&rsquo;t necessarily predict adult temperament.</p>
<h4>Adulthood</h4>
<p>Adults do best with a balance of movement, purposeful activity, mental enrichment, social time, and predictable rest. Keep adapting to their preferences and health.</p>
<h4>Senior years</h4>
<p>Older Aussies may enjoy:</p>
<ul><li>Shorter sniffing walks</li><li>Gentle retrieving</li><li>Low-impact obstacle games</li><li>Scent-based enrichment</li><li>Supportive bedding</li><li>Easy outdoor access</li><li>Closer attention to mobility</li><li>New things to learn</li><li>Plenty of companionship</li></ul>
<p>Getting older doesn&rsquo;t end their curiosity or need for connection. Adapt their activities instead of taking enrichment away.</p>
""",
                },
                {
                    "id": "misconceptions",
                    "q": "More than a beautiful working dog: common misconceptions",
                    "body": f"""
<h4>&ldquo;Australian Shepherds come from Australia.&rdquo;</h4>
<p>The breed as we know it was developed mainly in the United States.{cite('AKC', AKC)}</p>
<h4>&ldquo;All Australian Shepherds have blue eyes.&rdquo;</h4>
<p>Eye colors vary, and blue eyes aren&rsquo;t required.</p>
<h4>&ldquo;Every Australian Shepherd is merle.&rdquo;</h4>
<p>Black and red coats are also recognized, with different markings.</p>
<h4>&ldquo;Aussies are born without tails.&rdquo;</h4>
<p>Some have natural bobtails, some have full tails, and some have docked tails.</p>
<h4>&ldquo;Aussies need constant exercise.&rdquo;</h4>
<p>They benefit from meaningful physical and mental activity, but rest matters just as much.</p>
<h4>&ldquo;Aussies must live on a farm.&rdquo;</h4>
<p>Many thrive in other homes when their needs are met.</p>
<h4>&ldquo;A big backyard is enough.&rdquo;</h4>
<p>Outdoor space helps, but interaction, training, exploring, and emotional support matter too.</p>
<h4>&ldquo;Aussies are naturally obedient.&rdquo;</h4>
<p>Many are responsive learners, but training still takes clear communication, consistency, and positive reinforcement.</p>
<h4>&ldquo;Herding children is harmless.&rdquo;</h4>
<p>Chasing, circling, and nipping can become unsafe. Supervise, manage, and give them better outlets.</p>
<h4>&ldquo;Every Aussie is friendly with everyone.&rdquo;</h4>
<p>Some are reserved or selective with strangers. Respect that.</p>
<h4>&ldquo;A Velcro dog has separation anxiety.&rdquo;</h4>
<p>Loving company and being distressed when alone aren&rsquo;t the same thing.</p>
<h4>&ldquo;Merle Aussies are unhealthy.&rdquo;</h4>
<p>The merle pattern doesn&rsquo;t mean a dog has a health problem. Specific combinations, like double merle, raise the risk of hearing and vision problems.</p>
<h4>&ldquo;Miniature American Shepherds are just lower-energy Aussies.&rdquo;</h4>
<p>Smaller size doesn&rsquo;t guarantee lower activity or enrichment needs.</p>
<h4>&ldquo;More exercise will fix any behavior problem.&rdquo;</h4>
<p>Behavior problems can come from fear, anxiety, discomfort, overstimulation, learned habits, or the environment. The right response depends on the dog.</p>
""",
                },
            ],
        },
        {
            "id": "essentials",
            "title": "Enrichment essentials",
            "intro": "Helpful things to have on hand, what each one is for, and how to use it safely. We don&rsquo;t sell or endorse specific products. Choose sizes that suit your dog and supervise anything new.",
            "items": [
                {"id": "herding-balls", "q": "Herding balls", "body": "<p>A supervised outlet for movement instincts. Choose one too large to grab with the mouth and use it on soft, non-slip ground.</p>"},
                {"id": "agility-gear", "q": "Dog-safe agility equipment", "body": "<p>Low, stable equipment for age-appropriate coordination and teamwork. Skip high jumps for puppies and dogs with joint concerns.</p>"},
                {"id": "discs", "q": "Canine retrieving discs", "body": "<p>Soft, dog-specific discs for controlled, low throws. Avoid hard plastic discs and repeated high jumps.</p>"},
                {"id": "scent-kits", "q": "Scent-work kits", "body": "<p>Structured searching and problem-solving that tires the mind without over-exciting the body.</p>"},
                {"id": "puzzle-feeders", "q": "Puzzle feeders", "body": "<p>Mental work at mealtime. Start easy so your dog doesn&rsquo;t get frustrated.</p>"},
                {"id": "snuffle-mats", "q": "Snuffle mats", "body": "<p>Scatter food in the fabric for your dog to find by scent. Supervise dogs that chew fabric.</p>"},
                {"id": "retrieving-toys", "q": "Durable retrieving toys", "body": "<p>For controlled fetch and cooperative play. Choose toys too large to swallow and replace them when worn.</p>"},
                {"id": "tug-toys", "q": "Dog-safe tug toys", "body": "<p>For supervised, cooperative tug. A long handle keeps hands away from teeth.</p>"},
                {"id": "long-lines", "q": "Long training leads", "body": "<p>More freedom to explore in suitable places. Attach to a well-fitted harness, not a collar, and watch for tangles.</p>"},
                {"id": "harnesses", "q": "Properly fitted harnesses", "body": "<p>Comfortable, secure walks and exploring. Recheck the fit as your dog grows or changes weight.</p>"},
                {"id": "relax-mats", "q": "Relaxation mats", "body": "<p>A consistent place to practice settling, useful with the settle station activity above.</p>"},
                {"id": "brushes", "q": "Double-coat grooming brushes", "body": "<p>Tools made for double coats help remove loose undercoat and prevent mats behind the ears and on the hindquarters.</p>"},
                {"id": "beds", "q": "Supportive dog beds", "body": "<p>A comfortable place to recover and rest, especially for older dogs and joints.</p>"},
                {"id": "water-bowls", "q": "Outdoor water bowls", "body": "<p>Fresh water during outdoor play. Choose a stable, tip-resistant bowl and refill it often.</p>"},
            ],
        },
    ],
    "closing_title": "Life is something they want to share with you.",
    "closing": [
        "For generations, Australian Shepherds have moved, worked, explored, and learned alongside people. Their instincts tell a story of intelligence, adaptability, and partnership.",
        "Today, their work might look a little different. Finding a hidden toy. Learning something new. Exploring a familiar trail. Following you into the backyard. Or simply resting nearby while you go about your day.",
        "Give their bodies opportunities to move. Give their minds something to discover. Give their curiosity room to grow. And give them the security to know they don&rsquo;t always need to be doing something.",
        "Because sometimes, simply being part of your life is one of the most meaningful things they can experience.",
        "<strong>Know their nature. Nurture their life.</strong>",
    ],
    "disclaimer": "Breed characteristics describe general tendencies, not guaranteed individual behaviors. Every dog is shaped by genetics, experiences, health, environment, and individual personality. This guide is educational and does not replace individualized veterinary or professional behavioral advice.",
    "sources": [
        ("American Kennel Club: Australian Shepherd", AKC),
        ("American Kennel Club: Miniature American Shepherd", AKC_MAS),
        ("Australian Shepherd Club of America: The Australian Shepherd", "https://asca.org/aussies/about-aussies/the-australian-shepherd/"),
        ("United States Australian Shepherd Association: Health and Genetics", "https://australianshepherds.org/programs/usasa-health-genetics-program/"),
        ("Royal Kennel Club: Australian Shepherd Breed Standard", RKC),
        ("Australian Shepherd Health &amp; Genetics Institute", ASHGI),
        ("Washington State University: MDR1 in Dogs", WSU),
        ("UC Davis Veterinary Genetics Laboratory: Collie Eye Anomaly", VGL_CEA),
        ("American Veterinary Society of Animal Behavior: Position Statements", AVSAB),
        ("Strain et al. (2009). Prevalence of deafness in dogs heterozygous or homozygous for the merle allele. Journal of Veterinary Internal Medicine", STRAIN),
        ("Weissl et al. (2012). Disease progression and treatment response of idiopathic epilepsy in Australian Shepherd dogs. Journal of Veterinary Internal Medicine", WEISSL),
        ("Mellersh et al. (2009). Mutation in HSF4 is associated with hereditary cataract in the Australian Shepherd. Veterinary Ophthalmology", HSF4),
    ],
}
