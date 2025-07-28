<script setup>
import { onMounted } from 'vue';
import { useRoute } from 'vue-router';
import { onBeforeMount } from 'vue';
import { ref } from 'vue';

const route = useRoute();

const category = ref({
    name: '',
    description: ''
});

onMounted(() => {
    // This is where you would typically fetch the category data to edit
    // For example, you might call an API to get the category details
    console.log('EditCategoryView mounted');
    console.log('Category ID:', route.params.id);

    fetch('http://127.0.0.1:5000/api/categories/' + route.params.id,{
        method:'GET',
        headers:{
            'Content-Type': 'application/json'
        }
    }).then((response)=> {
        if (response.ok) {
            return response.json();
        } else {
            console.error('Error fetching category data');
        }
    }).then((data)=>{
        console.log('Category data:', data);
        category.value.name = data.name;
        category.value.description = data.description;
    })
        
});

</script>

<template>
    <div>
        <form>
            <h1>Edit Category</h1>
            <div>
                <label for="name">Category Name:</label>
                <input type="text" id="name" v-model="category.name"/>
            </div>
            <div>
                <label for="description">Description:</label>
                <textarea id="description" v-model="category.description">{{ category.description }}</textarea>
            </div>
            <button type="submit">Save Changes</button>
        </form>
    </div>
</template>