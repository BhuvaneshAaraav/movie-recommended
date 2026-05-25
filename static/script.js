async function recommendMovie(){

    const movie =
        document.getElementById("movieSelect").value;

    if(movie === ""){

        alert("Please select a movie");

        return;
    }

    const response = await fetch('/recommend', {

        method:'POST',

        headers:{
            'Content-Type':'application/json'
        },

        body:JSON.stringify({
            movie:movie
        })
    });

    const data = await response.json();

    const results =
        document.getElementById('results');

    results.innerHTML = "";

    if(data.length === 0){

        results.innerHTML = `
            <div class="movie-card">
                Movie not found
            </div>
        `;

        return;
    }

    data.forEach(movie => {

        results.innerHTML += `
            <div class="movie-card">
                <h3>${movie}</h3>
            </div>
        `;
    });
}
