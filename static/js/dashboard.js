let enterprise=[];

let currentEnvironment=null;

let currentServer=null;



window.onload=async function(){

    await loadEnterprise();

};



document

.getElementById("refreshBtn")

.addEventListener("click",function(){

    loadDashboard(currentEnvironment,currentServer);

});



async function loadEnterprise(){

    enterprise=await getEnterprise();

    populateEnvironmentDropdown();

}



function populateEnvironmentDropdown(){

    const env=document.getElementById("environmentSelect");

    env.innerHTML="";



    enterprise.forEach(function(item){

        const option=document.createElement("option");

        option.value=item.environment;

        option.text=item.environment.toUpperCase();

        env.appendChild(option);

    });



    env.onchange=function(){

        currentEnvironment=this.value;

        populateServers();

    };



    if(enterprise.length){

        currentEnvironment=enterprise[0].environment;

        env.value=currentEnvironment;

        populateServers();

    }

}



function populateServers(){

    const server=document.getElementById("serverSelect");



    server.innerHTML="";



    const env=enterprise.find(

        e=>e.environment===currentEnvironment

    );



    env.servers.forEach(function(item){

        const option=document.createElement("option");

        option.value=item.name;

        option.text=item.name;

        server.appendChild(option);

    });



    server.onchange=function(){

        currentServer=this.value;

        loadDashboard(

            currentEnvironment,

            currentServer

        );

    };



    currentServer=env.servers[0].name;

    server.value=currentServer;



    loadDashboard(

        currentEnvironment,

        currentServer

    );

}



async function loadDashboard(environment,server){

    const data=await getDashboardData(

        environment,

        server

    );



    if(!data){

        alert("Unable to load dashboard.");

        return;

    }



    populateSummary(data);

    populateInsights(data);

    populateLargestFiles(data);

    drawStorageChart(data);

    drawForecastChart(data);

}