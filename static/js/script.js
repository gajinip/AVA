function startAVA(){

fetch("/start")
.then(res => res.json())
.then(data => {

console.log(data)

})

}

async function updateLogs(){
    try {
        const res = await fetch("/logs");
        if (!res.ok) return; // Skip if server is down
        const data = await res.json();

        let logBox = document.getElementById("logs");
        logBox.innerHTML = "";

        data.logs.forEach(line => {
            let p = document.createElement("p");
            p.textContent = line;
            logBox.appendChild(p);
        });

        // Useful: Auto-scroll to the bottom of logs
        logBox.scrollTop = logBox.scrollHeight;
    } catch (error) {
        console.error("Connection lost to AVA...");
    }
}

setInterval(updateLogs,500)

// ================= STATUS CHECK =================

async function updateStatus(){

try{

const res = await fetch("/status")
if(!res.ok) return

const data = await res.json()

let circle = document.getElementById("voiceCircle")

circle.classList.remove("listening","speaking")

if(data.mode=="listening"){

circle.classList.add("listening")

}

else if(data.mode=="speaking"){

circle.classList.add("speaking")

}

}catch(e){

console.log("Status check failed")

}

}
setInterval(updateStatus,500)