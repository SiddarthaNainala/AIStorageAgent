// =============================================
// AI Storage Management Dashboard
// UI Functions
// =============================================

// ----------------------------------------------------
// Populate KPI Summary Cards
// ----------------------------------------------------

function populateSummary(data) {

    const summary = data.summary;

    document.getElementById("capacityCard").innerHTML =
        summary.totalCapacity.toFixed(2) + " GB";

    document.getElementById("usedCard").innerHTML =
        summary.totalUsed.toFixed(2) + " GB";

    document.getElementById("recoverableCard").innerHTML =
        summary.estimatedRecoverableGB.toFixed(2) + " GB";

    document.getElementById("riskCard").innerHTML =
        data.decisionEngine.riskScore;

}

// ----------------------------------------------------
// AI Decision Center
// ----------------------------------------------------

function populateInsights(data) {

    const container = document.getElementById("decisionContainer");

    if (!container)
        return;

    container.innerHTML = "";

    if (!data.decisionEngine ||
        !data.decisionEngine.insights ||
        data.decisionEngine.insights.length === 0) {

        container.innerHTML = `

            <div class="insight insightHealthy">

                <h3>No AI Decisions</h3>

                <p>

                    The environment is healthy.
                    No recommendations are currently generated.

                </p>

            </div>

        `;

        return;
    }

    data.decisionEngine.insights.forEach(item => {

        let badge = "badgeHealthy";
        let card = "insightHealthy";

        if (item.severity === "Critical") {

            badge = "badgeCritical";
            card = "insightCritical";

        }
        else if (item.severity === "Warning") {

            badge = "badgeWarning";
            card = "insightWarning";

        }

        container.innerHTML += `

        <div class="insight ${card} fadeIn">

            <div style="display:flex;justify-content:space-between;align-items:center;">

                <h3>${item.title}</h3>

                <span class="badge ${badge}">

                    ${item.severity}

                </span>

            </div>

            <br>

            <p>${item.description}</p>

            <br>

            <div class="metric">

                <span>Confidence</span>

                <span>${item.confidence}%</span>

            </div>

            <div class="metric">

                <span>Recoverable Space</span>

                <span>${item.estimatedRecoveryGB} GB</span>

            </div>

            <div class="metric">

                <span>Automation</span>

                <span>${item.automationReady ? "Ready" : "Manual Review"}</span>

            </div>

            <div class="metric">

                <span>Generated On</span>

                <span>${item.generatedOn}</span>

            </div>

            <br>

            <button class="actionButton">

                Generate PowerShell

            </button>

            <button class="actionButton">

                Generate SQL

            </button>

        </div>

        `;

    });

}

// ----------------------------------------------------
// Largest Files Table
// ----------------------------------------------------

function populateLargestFiles(data) {

    const tbody = document.getElementById("largestFilesTable");

    if (!tbody)
        return;

    tbody.innerHTML = "";

    if (!data.fileAnalysis ||
        !data.fileAnalysis.largestFiles) {

        return;

    }

    data.fileAnalysis.largestFiles.forEach(file => {

        tbody.innerHTML += `

        <tr>

            <td>${file.name}</td>

            <td>${file.mount}</td>

            <td>${file.extension}</td>

            <td>${file.sizeGB} GB</td>

        </tr>

        `;

    });

}