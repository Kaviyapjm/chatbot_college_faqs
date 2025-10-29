import streamlit as st

# Title and description
st.title("🎓 RIT College FAQ Chatbot")
st.write("Ask me anything about admissions, placements, hostels, fees, and more!")

# FAQ database
faqs = {
    # Admissions & Academics
    "eligibility": "Candidates must have completed 10+2 with Physics, Chemistry, and Mathematics. A minimum aggregate of 50% is required.",
    "lateral entry": "Yes, diploma holders can apply for lateral entry into the second year of B.Tech programs.",
    "academic calendar": "The semester begins in August and ends in December. Mid-semester exams are in October, and final exams in December.",
    "internal marks": "Internal marks are based on assignments, attendance, and three internal assessments.",
    "electives": "Yes, students can choose from a wide range of electives in their third and final years.",

    # Campus Facilities
    "library": "The library is open from 8 AM to 8 PM. Students can borrow up to 3 books for 15 days.",
    "wifi": "Yes, high-speed Wi-Fi is available across the campus for registered students.",
    "labs": "Dedicated labs with GPU-enabled systems and pre-installed AI tools are available.",
    "printing": "Printing and photocopying are available in the library and admin block.",
    "medical": "A health center with a resident nurse and visiting doctor is available during working hours.",

    # Hostel
    "hostel rules": "Hostel curfew is 8:30 PM. Students must sign in/out and maintain discipline.",
    "roommates": "Roommate requests are considered during allocation but not guaranteed.",
    "laundry": "Laundry services are available twice a week for all hostel residents.",
    "international hostel": "Yes, a dedicated block is available for international students with additional amenities.",

    # Placements & Internships
    "companies": "Companies like Infosys, TCS, Wipro, Amazon, and Zoho regularly visit for recruitment.",
    "internships": "Yes, internships are mandatory from the third year onwards and are part of the curriculum.",
    "internship support": "The placement cell helps students find internships and provides training sessions.",
    "average package": "The average package is ₹4.5 LPA, with top offers going up to ₹12 LPA.",

    # Fees & Scholarships
    "fee structure": "The annual fee is approximately ₹1,25,000 including tuition and lab charges.",
    "scholarships": "Yes, scholarships are awarded based on academic performance and entrance scores.",
    "installments": "Yes, fees can be paid in two installments per semester.",

    # Events & Clubs
    "cultural fest": "'RIT Utsav' is the annual cultural fest with music, dance, and tech events.",
    "ai club": "Yes, the AI Club organizes workshops, hackathons, and guest lectures.",
    "join club": "Club registrations open at the start of each semester via the student portal.",

    # Contact & Support
    "contact": "You can email admin@rit.ac.in or call +91-44-12345678 during office hours.",
    "grievance": "Students can submit grievances via the online portal or contact the student welfare officer.",

    # General
    "canteen": "The canteen offers vegetarian and non-vegetarian meals at affordable prices.",
    "sports": "We have facilities for cricket, football, basketball, and indoor games.",
    "exam": "Semester exams are conducted in November and April. Internal assessments happen monthly.",
    "attendance": "Minimum 75% attendance is required to appear for exams.",
    "faculty": "Our faculty are experienced and hold PhDs in their respective fields."
}

# Chatbot logic
def get_response(user_input):
    user_input = user_input.lower()
    for keyword in faqs:
        if keyword in user_input:
            return faqs[keyword]
    return "Sorry, I couldn't understand your question. Try asking about admissions, placements, hostels, or fees."

# Input box
user_query = st.text_input("Type your question here:")

# Display response
if user_query:
    response = get_response(user_query)
    st.markdown(f"**Chatbot:** {response}")