
import pandas as pd
from pathlib import Path

# Project dataset folder
output_folder = Path("../datasets")
output_folder.mkdir(parents=True, exist_ok=True)

# Collection date
collection_date = "2026-12-02"

# Volunteer opportunities collected from Volunteer Bucks
data = [
    {
        "opportunity_id": 1,
        "opportunity_title": "Volunteer Assistant Treasurer",
        "organisation": "1st Little Chalfont Scouts",
        "location": "Little Chalfont, Amersham",
        "postcode": "HP8 4UD",
        "category": "Finance; Trusteeship; Youth work",
        "role_type": "Organisation role",
        "hours": "0-2 hours/month",
        "available_spots": 1,
        "dbs_required": "Yes",
        "training_provided": "Yes",
        "description": "Support the treasurer and provide financial oversight as a trustee.",
        "source_url": "https://www.volunteerbucks.org.uk/o/1st-Little-Chalfont-Scouts/opportunities/Volunteer-Assistant-Treasurer/131580",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 2,
        "opportunity_title": "Art & Craft Volunteer",
        "organisation": "SeeAbility",
        "location": "Aylesbury",
        "postcode": "",
        "category": "Arts; Disability support; Wellbeing",
        "role_type": "Organisation role",
        "hours": "1-2 hours/week",
        "available_spots": 3,
        "dbs_required": "Not stated",
        "training_provided": "Yes",
        "description": "Support people with learning disabilities, autism and sight loss through creative activities.",
        "source_url": "https://www.volunteerbucks.org.uk/o/SeeAbilityBucks/opportunities/Art--Craft-volunteer/131574",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 3,
        "opportunity_title": "Admin Volunteer - Aylesbury",
        "organisation": "SeeAbility",
        "location": "Aylesbury",
        "postcode": "",
        "category": "Administration; Health; Disability support",
        "role_type": "Organisation role",
        "hours": "2-4 hours/week",
        "available_spots": 2,
        "dbs_required": "Not stated",
        "training_provided": "Yes",
        "description": "Assist with administration, database records, data collection and telephone tasks.",
        "source_url": "https://www.volunteerbucks.org.uk/o/SeeAbilityBucks/opportunities/Admin-Volunteer---Aylesbury/131562",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 4,
        "opportunity_title": "Peer Support Facilitator",
        "organisation": "Survivors of Bereavement by Suicide",
        "location": "Aylesbury",
        "postcode": "",
        "category": "Community; Health; Wellbeing",
        "role_type": "Organisation role",
        "hours": "2-5 hours/month",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Yes",
        "description": "Facilitate peer support groups for people bereaved by suicide.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Survivors-of-Bereavement-by-Suicide2/opportunities/Peer-Support-Facilitator/131536",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 5,
        "opportunity_title": "Climate Bites Speaker Event",
        "organisation": "Climate Action Wendover",
        "location": "Wendover",
        "postcode": "HP22 6DU",
        "category": "Environment; Community; Sustainability",
        "role_type": "One-off community event",
        "hours": "4 December, 11:30-12:30",
        "available_spots": 39,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "One-off speaker event about nature-friendly housing and development.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Climate-Action-Wendover/opportunities/Climate-Bites-Speaker-Event/131481",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 6,
        "opportunity_title": "Secretary/Volunteer",
        "organisation": "Dan's Community Group",
        "location": "Aylesbury",
        "postcode": "",
        "category": "Administration; Trusteeship; Coordination",
        "role_type": "Organisation role",
        "hours": "Flexible",
        "available_spots": 1,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "Attend meetings, take minutes, follow up actions and occasionally organise community activities.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Dans-Community-Group/opportunities/SecretaryVolunteer/131451",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 7,
        "opportunity_title": "Bookkeeper or Accountant",
        "organisation": "Southcourt Boxing Club",
        "location": "Aylesbury",
        "postcode": "HP21 8LF",
        "category": "Finance; Administration; Community",
        "role_type": "Organisation role",
        "hours": "Flexible; a few hours",
        "available_spots": 1,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "Organise financial records and help prepare information for Companies House and HMRC.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Southcourt-Boxing-Club/opportunities/Bookkeeper-or-accountant/131397",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 8,
        "opportunity_title": "Volunteer Shopping Companion",
        "organisation": "BucksVision",
        "location": "Flexible location",
        "postcode": "",
        "category": "Befriending; Disability support; Older people",
        "role_type": "Organisation role",
        "hours": "Flexible",
        "available_spots": None,
        "dbs_required": "Enhanced",
        "training_provided": "Yes",
        "description": "Support blind and partially sighted people during shopping trips and provide companionship.",
        "source_url": "https://www.volunteerbucks.org.uk/o/BucksVision/opportunities/Volunteer-Shopping-Companion/131383",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 9,
        "opportunity_title": "Volunteer Co-ordinator",
        "organisation": "Chiltern ADHD Clinic CIC",
        "location": "Flexible remote",
        "postcode": "",
        "category": "Coordination; Health; Community",
        "role_type": "Organisation role",
        "hours": "5-15 hours/week",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Director support",
        "description": "Coordinate volunteers, allocate tasks, monitor projects and support the volunteer team.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Chiltern-ADHD-Clinic-CIC/opportunities/Volunteer-Co-ordinator/131357",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 10,
        "opportunity_title": "E-Commerce Assistant",
        "organisation": "RSPCA Buckinghamshire South",
        "location": "Chesham",
        "postcode": "HP5 1BW",
        "category": "Marketing; Animal welfare; Digital skills",
        "role_type": "Organisation role",
        "hours": "2 hours/week",
        "available_spots": 3,
        "dbs_required": "Yes",
        "training_provided": "Yes",
        "description": "Research, photograph and list donated items online and manage eBay sales.",
        "source_url": "https://www.volunteerbucks.org.uk/o/RSPCA-Buckinghamshire-South/opportunities/E-Commerce-Assistant/131300",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 11,
        "opportunity_title": "Children and Young People's Counsellor Volunteer",
        "organisation": "Rennie Grove Peace Hospice Care",
        "location": "Buckinghamshire; flexible location",
        "postcode": "",
        "category": "Counselling; Youth work; Health",
        "role_type": "Organisation role",
        "hours": "16 hours/month",
        "available_spots": 1,
        "dbs_required": "Enhanced",
        "training_provided": "Yes",
        "description": "Provide counselling support to children and young people experiencing illness, bereavement or change.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Rennie-Grove-Peace-Hospice-Care/opportunities/Children-and-young-peoples-counsellor-volunteer-Buckinghamshire/131296",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 12,
        "opportunity_title": "Educational Groups Visit Co-ordinator",
        "organisation": "Countryways Road Farm",
        "location": "Great Missenden",
        "postcode": "HP16 9LS",
        "category": "Administration; Coordination; Education",
        "role_type": "Organisation role",
        "hours": "A few hours/week; flexible",
        "available_spots": 1,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "Organise educational visits, manage bookings and coordinate visit administration.",
        "source_url": "https://www.volunteerbucks.org.uk/o/roadfarmcountryways/opportunities/Educational-Groups-Visit-Co-ordinator/131125",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 13,
        "opportunity_title": "Volunteer Fundraising & Grants Coordinator",
        "organisation": "Countryways Road Farm",
        "location": "Great Missenden",
        "postcode": "HP16 9LS",
        "category": "Fundraising; Marketing; Community",
        "role_type": "Organisation role",
        "hours": "A few hours/week; flexible",
        "available_spots": 2,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "Research grants, prepare funding applications and coordinate local fundraising.",
        "source_url": "https://www.volunteerbucks.org.uk/o/roadfarmcountryways/opportunities/Volunteer-Fundraising--Grants-Coordinator/131122",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 14,
        "opportunity_title": "Community Engagement Volunteer",
        "organisation": "SSAFA, the Armed Forces Charity",
        "location": "Buckinghamshire-wide",
        "postcode": "",
        "category": "Community; Outreach; Fundraising",
        "role_type": "Organisation role",
        "hours": "Flexible",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Yes",
        "description": "Raise awareness, support events and connect Armed Forces families with services.",
        "source_url": "https://www.volunteerbucks.org.uk/o/SSAFA-the-Armed-Forces-Charity1/opportunities/Community-Engagement-Volunteer-Buckinghamshire-wide/131075",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 15,
        "opportunity_title": "Volunteer Caseworker",
        "organisation": "SSAFA, the Armed Forces Charity",
        "location": "Buckinghamshire-wide; home-based",
        "postcode": "",
        "category": "Casework; Administration; Welfare",
        "role_type": "Organisation role",
        "hours": "1-2 hours/week per case",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Yes",
        "description": "Assess support needs, write case reports and refer veterans and families to specialist help.",
        "source_url": "https://www.volunteerbucks.org.uk/o/SSAFA-the-Armed-Forces-Charity1/opportunities/Volunteer-Caseworker-Buckinghamshire-Wide/131074",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 16,
        "opportunity_title": "Non-Executive Director - Finance",
        "organisation": "Khepera",
        "location": "High Wycombe",
        "postcode": "HP13 6EE",
        "category": "Finance; Governance; Trusteeship",
        "role_type": "Organisation role",
        "hours": "Flexible; quarterly or bi-monthly meetings",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "Provide financial oversight, budgeting advice and strategic financial guidance.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Khepera/opportunities/Non-Executive-Director---Finance/130778",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 17,
        "opportunity_title": "Non-Executive Director - Marketing",
        "organisation": "Khepera",
        "location": "High Wycombe",
        "postcode": "HP13 6EE",
        "category": "Marketing; Business development; Governance",
        "role_type": "Organisation role",
        "hours": "Flexible; quarterly or bi-monthly meetings",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "Provide strategic marketing, communications and partnership development advice.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Khepera/opportunities/Non-Executive-Director---Marketing/130777",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 18,
        "opportunity_title": "Join Us - Amersham & District Residents Association",
        "organisation": "Amersham Town Council",
        "location": "Amersham and Chesham Bois",
        "postcode": "",
        "category": "Environment; Community; Heritage",
        "role_type": "One-off community listing",
        "hours": "Not stated",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "Support residents' involvement in local environmental and community issues.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Amersham-Town-Council/opportunities/Join-Us---Amersham--District-Residents-Association/130724",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 19,
        "opportunity_title": "Amersham Hospital Garden Volunteers",
        "organisation": "Amersham Town Council",
        "location": "Amersham Hospital, Amersham",
        "postcode": "HP7 0JD",
        "category": "Gardening; Environment; Community",
        "role_type": "One-off (as listed); recurring sessions described",
        "hours": "Weekdays: 6 hours/month; weekends: 2 hours/month",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Not stated",
        "description": "Help maintain hospital gardens through planting, pruning, weeding and propagation.",
        "source_url": "https://www.volunteerbucks.org.uk/o/Amersham-Town-Council/opportunities/Amersham-Hospital-Garden-Volunteers/130723",
        "collection_date": collection_date
    },
    {
        "opportunity_id": 20,
        "opportunity_title": "Fundraiser and Event Helper",
        "organisation": "RSPCA Buckinghamshire South",
        "location": "Chesham",
        "postcode": "HP5 1BW",
        "category": "Fundraising; Events; Animal welfare",
        "role_type": "Organisation role",
        "hours": "Flexible; 2-hour weekend slots",
        "available_spots": None,
        "dbs_required": "Not stated",
        "training_provided": "Yes",
        "description": "Support fundraising events, collect donations and engage with the public.",
        "source_url": "https://www.volunteerbucks.org.uk/o/RSPCA-Buckinghamshire-South/opportunities/Fundraiser-and-Event-Helper/130172",
        "collection_date": collection_date
    }
]

# Convert records to a DataFrame
df = pd.DataFrame(data)

# Check duplicate source URLs
duplicates = df["source_url"].duplicated().sum()

# Save the dataset
output_file = output_folder / "dataset5_volunteer_opportunities.csv"
df.to_csv(output_file, index=False, encoding="utf-8-sig")

# Display quality checks
print("Dataset 5 created successfully!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Duplicate source URLs:", duplicates)
print("Missing values by column:")
print(df.isnull().sum())
print("Saved to:", output_file.resolve())
