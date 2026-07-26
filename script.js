function searchStaff() {

    let input = document.getElementById("searchBox");
    let filter = input.value.toUpperCase();

    let table = document.getElementById("staffTable");
    let tr = table.getElementsByTagName("tr");

    for(let i = 1; i < tr.length; i++) {

        let td = tr[i].getElementsByTagName("td")[1];

        if(td) {

            let txtValue = td.textContent || td.innerText;

            if(txtValue.toUpperCase().indexOf(filter) > -1) {
                tr[i].style.display = "";
            }
            else {
                tr[i].style.display = "none";
            }
        }
    }
}