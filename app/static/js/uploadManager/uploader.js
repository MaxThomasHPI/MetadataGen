import {loadData} from "../metadataLoader/loadingManager.js";

export async function uploadFile() {
    let file = document.getElementById("file_upload").files[0];

    file = await file.text();
    file = JSON.parse(file);

    if(Object.keys(file).includes("attributes")){
            file = file["attributes"];
    }

    await loadData(file);
}