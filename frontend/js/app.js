const API_URL = "http://localhost:8000";

async function fetchListings() {
    try {
        const response = await fetch(`${API_URL}/listings/`);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error("Error fetching listings:", error);
        return [];
    }
}

async function analyzeWaste(description) {
    try {
        const response = await fetch(`${API_URL}/analyze/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ query: description })
        });
        const data = await response.json();
        return data;
    } catch (error) {
        console.error("Error analyzing waste:", error);
        alert("Cannot connect to AI backend. Is it running?");
    }
}

async function createListing(listingData) {
    try {
        const response = await fetch(`${API_URL}/listings/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(listingData)
        });
        const data = await response.json();
        return data;
    } catch (error) {
        console.error("Error creating listing:", error);
    }
}

// Utility to render listings
function renderListings(listings, containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;

    if (listings.length === 0) {
        container.innerHTML = `<p class="text-gray-400 text-center py-10">No recent activity</p>`;
        return;
    }

    container.innerHTML = listings.reverse().map(listing => `
        <div class="bg-gray-50 p-5 rounded-2xl border border-white hover:border-green-200 transition-all hover:bg-white hover:shadow-sm">
            <div class="flex justify-between items-start mb-3">
                <h4 class="font-bold text-gray-800">${listing.title}</h4>
                <div class="flex flex-col items-end">
                    <span class="text-[10px] font-black text-green-600 bg-green-100 px-2 py-0.5 rounded-full uppercase tracking-tighter">
                        ${listing.weight_kg}kg
                    </span>
                    ${listing.market_demand ? `<span class="text-[7px] font-bold text-indigo-600 mt-1 uppercase">Demand: ${listing.market_demand}</span>` : ''}
                </div>
            </div>
            <p class="text-xs text-gray-500 line-clamp-2 mb-4">${listing.description}</p>
            <div class="flex items-center justify-between mt-auto">
                <div class="flex items-center space-x-2">
                    <div class="w-6 h-6 bg-green-100 rounded-full flex items-center justify-center text-[10px] text-green-700 font-bold">
                        ${listing.company_name ? listing.company_name[0] : 'G'}
                    </div>
                    <div>
                        <p class="text-[10px] text-gray-800 font-bold">${listing.company_name || 'Generic Co'}</p>
                        <div class="flex items-center space-x-1">
                             <span class="text-[8px] text-green-600 font-medium">♻️ ${listing.circular_score || 5}/10</span>
                             ${listing.is_magnetic ? '<span class="text-[8px] text-blue-500 font-medium">🧲</span>' : ''}
                        </div>
                    </div>
                </div>
                <div class="text-[10px] bg-white border border-gray-100 px-2 py-1 rounded-lg text-gray-600 shadow-sm font-semibold capitalize">
                    ${listing.material_category}
                </div>
            </div>
        </div>
    `).join('');
}
