
from flask import Blueprint, render_template, request, abort

main = Blueprint("main", __name__)


# ==========================================
# SAMPLE PROPERTY DATA
# ==========================================

properties_data = [
    {
        "id": 1,
        "title": "Luxury Modern Villa",
        "type": "House",
        "purpose": "Sale",
        "location": "Kigali, Nyarutarama",
        "price": 450000000,
        "bedrooms": 5,
        "bathrooms": 4,
        "image": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=1200",
        "featured": True,
        "description": (
            "Discover this beautiful luxury modern villa in Nyarutarama. "
            "The property offers spacious living areas, modern finishes, "
            "comfortable bedrooms and an attractive residential setting. "
            "It is ideal for families looking for comfort and privacy."
        )
    },
    {
        "id": 2,
        "title": "Modern Family Apartment",
        "type": "Apartment",
        "purpose": "Rent",
        "location": "Kigali, Kimihurura",
        "price": 1200000,
        "bedrooms": 3,
        "bathrooms": 2,
        "image": "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=1200",
        "featured": True,
        "description": (
            "A modern family apartment in Kimihurura, with a comfortable "
            "interior layout and convenient access to Kigali services. "
            "Suitable for families and professionals."
        )
    },
    {
        "id": 3,
        "title": "Executive Family Home",
        "type": "House",
        "purpose": "Sale",
        "location": "Kigali, Rebero",
        "price": 280000000,
        "bedrooms": 4,
        "bathrooms": 3,
        "image": "https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?w=1200",
        "featured": True,
        "description": (
            "An executive family home in Rebero, offering generous "
            "living space, multiple bedrooms and a welcoming residential "
            "environment."
        )
    },
    {
        "id": 4,
        "title": "Commercial Office Space",
        "type": "Commercial",
        "purpose": "Rent",
        "location": "Kigali, Kacyiru",
        "price": 2500000,
        "bedrooms": 0,
        "bathrooms": 2,
        "image": "https://images.unsplash.com/photo-1497366754035-f200968a6e72?w=1200",
        "featured": True,
        "description": (
            "A commercial office space in Kacyiru, suitable for businesses "
            "seeking a professional working environment in Kigali."
        )
    },
    {
        "id": 5,
        "title": "Residential Land",
        "type": "Land",
        "purpose": "Sale",
        "location": "Kigali, Kicukiro",
        "price": 85000000,
        "bedrooms": 0,
        "bathrooms": 0,
        "image": "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1200",
        "featured": True,
        "description": (
            "A residential land opportunity in Kicukiro, suitable for "
            "a private residential development, subject to verification "
            "of the land title and applicable planning requirements."
        )
    },
    {
        "id": 6,
        "title": "Contemporary Apartment",
        "type": "Apartment",
        "purpose": "Rent",
        "location": "Kigali, Gacuriro",
        "price": 950000,
        "bedrooms": 2,
        "bathrooms": 2,
        "image": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=1200",
        "featured": True,
        "description": (
            "A contemporary apartment in Gacuriro, featuring a modern "
            "interior and a practical layout for comfortable city living."
        )
    }
]


# ==========================================
# PROPERTY FILTER FUNCTION
# ==========================================

def filter_properties(properties):
    search = request.args.get("search", "").strip()
    purpose = request.args.get("purpose", "").strip()
    property_type = request.args.get("property_type", "").strip()
    location = request.args.get("location", "").strip()

    filtered = properties.copy()

    if search:
        filtered = [
            p for p in filtered
            if search.lower() in p["title"].lower()
            or search.lower() in p["location"].lower()
        ]

    if purpose:
        filtered = [
            p for p in filtered
            if p["purpose"].lower() == purpose.lower()
        ]

    if property_type:
        filtered = [
            p for p in filtered
            if p["type"].lower() == property_type.lower()
        ]

    if location:
        filtered = [
            p for p in filtered
            if location.lower() in p["location"].lower()
        ]

    return filtered, search, purpose, property_type, location


# ==========================================
# HOMEPAGE
# ==========================================

@main.route("/")
def home():
    filtered_properties, search, purpose, property_type, location = (
        filter_properties(properties_data)
    )

    return render_template(
        "home.html",
        properties=filtered_properties,
        search=search,
        purpose=purpose,
        property_type=property_type,
        location=location
    )


# ==========================================
# PROPERTIES LISTING PAGE
# ==========================================

@main.route("/properties")
def properties():
    filtered_properties, search, purpose, property_type, location = (
        filter_properties(properties_data)
    )

    return render_template(
        "properties.html",
        properties=filtered_properties,
        search=search,
        purpose=purpose,
        property_type=property_type,
        location=location
    )


# ==========================================
# PROPERTY DETAILS PAGE
# ==========================================

@main.route("/properties/<int:property_id>")
def property_detail(property_id):

    property_item = next(
        (p for p in properties_data if p["id"] == property_id),
        None
    )

    if property_item is None:
        abort(404)

    return render_template(
        "property_detail.html",
        property=property_item
    )


# ==========================================
# ABOUT PAGE
# ==========================================

@main.route("/about")
def about():
    return render_template("about.html")


# ==========================================
# CONTACT PAGE
# ==========================================

@main.route("/contact")
def contact():
    return render_template("contact.html")
