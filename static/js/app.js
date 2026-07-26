document.addEventListener("DOMContentLoaded", () => {
    const input = document.querySelector("#vehicle_image");
    if (input) {
        input.addEventListener("change", () => {
            if (input.files.length > 0) {
                console.log(`Selected image: ${input.files[0].name}`);
            }
        });
    }
});
