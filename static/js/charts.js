let storageChart;

let forecastChart;


// ========================================

function drawStorageChart(data){

    const labels=[];

    const values=[];

    data.mounts.forEach(m=>{

        labels.push(m.name);

        values.push(m.usedPercent);

    });

    if(storageChart){

        storageChart.destroy();

    }

    storageChart=new Chart(

        document.getElementById("storageChart"),

        {

            type:"bar",

            data:{

                labels:labels,

                datasets:[{

                    label:"Used %",

                    data:values

                }]

            },

            options:{

                responsive:true,

                plugins:{

                    legend:{

                        display:false

                    }

                },

                scales:{

                    y:{

                        beginAtZero:true,

                        max:100

                    }

                }

            }

        }

    );

}



// ========================================

function drawForecastChart(data){

    const labels=[];

    const values=[];

    data.forecast.forEach(f=>{

        labels.push(f.mount);

        values.push(f.predictedFullInDays);

    });

    if(forecastChart){

        forecastChart.destroy();

    }

    forecastChart=new Chart(

        document.getElementById("forecastChart"),

        {

            type:"line",

            data:{

                labels:labels,

                datasets:[{

                    label:"Days Remaining",

                    data:values,

                    tension:.4,

                    fill:false

                }]

            },

            options:{

                responsive:true

            }

        }

    );

}