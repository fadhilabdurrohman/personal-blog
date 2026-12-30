import { fetchPosts } from "./post-api.js";
import { renderPosts, renderTopics } from "./post-renderer.js";

const endpoint = document.querySelector(".post-list").dataset.api;
const searchInput = document.querySelector(".search-bar");
const searchButton = document.querySelector(".search-button");
const topicFilter = document.querySelector(".topic-filter");
const postList = document.querySelector(".post-items");
const init = new URLSearchParams(window.location.search); // Init state
let q = init.get("query") || "";
let topic = init.get("topic") || "";
searchInput.value = q;

// Load posts
async function loadPosts() {
    if (searchButton.disabled) return;
    searchButton.disabled = true;
    postList.textContent = "Loading...";
    const params = new URLSearchParams();

    if (q) params.set("query", q);
    if (topic) params.set("topic", topic);

    try {
        const data = await fetchPosts(endpoint, params);
        const url = new URL(window.location.href);
        renderTopics(topicFilter, data.topics, topic, selectTopic);
        renderPosts(postList, data.posts);
        url.search = params.toString();
        history.replaceState(null, "", url);
    } catch (error) {
        postList.textContent = "Failed to load posts. Please try again.";
        console.error(error);
    } finally {
        searchButton.disabled = false;
    }
}

// Topic filter
function selectTopic(name) {
    if (searchButton.disabled) return;
    topic = name;
    searchInput.value = q;
    loadPosts();
}

// Search
searchButton.onclick = () => {
    q = searchInput.value.trim();
    loadPosts();
};

loadPosts();