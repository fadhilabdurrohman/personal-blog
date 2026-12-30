import { fetchPosts } from "./post-api.js";
import { renderPagination, renderPosts, renderTopics } from "./post-renderer.js";

const endpoint = document.querySelector(".post-list").dataset.api;
const searchInput = document.querySelector(".search-bar");
const searchButton = document.querySelector(".search-button");
const topicFilter = document.querySelector(".topic-filter");
const postList = document.querySelector(".post-items");
const pagination = document.querySelector(".pagination");
const init = new URLSearchParams(window.location.search); // Init state
let q = init.get("query") || "";
let topic = init.get("topic") || "";
let page = Number(init.get("page")) || 1;
searchInput.value = q;

// Load posts
async function loadPosts() {
    if (searchButton.disabled) return;
    searchButton.disabled = true;
    postList.textContent = "Loading...";
    pagination.replaceChildren();
    const params = new URLSearchParams();

    if (q) params.set("query", q);
    if (topic) params.set("topic", topic);
    if (page > 1) params.set("page", page);

    try {
        const data = await fetchPosts(endpoint, params);
        const url = new URL(window.location.href);
        page = data.page;

        renderTopics(topicFilter, data.topics, topic, selectTopic);
        renderPosts(postList, data.posts);
        renderPagination(pagination, page, data.total_pages, changePage);

        if (page > 1) {
            params.set("page", page);
        } else {
            params.delete("page");
        }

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
    page = 1;
    loadPosts();
}

// Pagination
function changePage(number) {
    page = number;
    loadPosts();
    window.scrollTo({top: 0, behavior: "smooth"});
}

// Search
searchButton.onclick = () => {
    q = searchInput.value.trim();
    page = 1;
    loadPosts();
};

loadPosts();