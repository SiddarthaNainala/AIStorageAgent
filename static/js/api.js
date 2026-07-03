// ==========================================
// Enterprise API Service
// ==========================================

async function getEnterprise() {

    try {

        const response = await fetch("/api/enterprise");

        if (!response.ok) {

            throw new Error("Unable to load enterprise.");

        }

        return await response.json();

    }

    catch (error) {

        console.error(error);

        return [];

    }

}


// ==========================================
// Dashboard API
// ==========================================

async function getDashboardData(environment, server) {

    try {

        let url = "/api/dashboard";

        const params = [];

        if (environment) {

            params.push(
                "environment=" + encodeURIComponent(environment)
            );

        }

        if (server) {

            params.push(
                "server=" + encodeURIComponent(server)
            );

        }

        if (params.length > 0) {

            url += "?" + params.join("&");

        }

        const response = await fetch(url);

        if (!response.ok) {

            throw new Error("Unable to fetch dashboard.");

        }

        return await response.json();

    }

    catch (error) {

        console.error(error);

        return null;

    }

}