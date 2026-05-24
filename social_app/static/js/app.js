// Client-side interactions and AJAX Operations
document.addEventListener('DOMContentLoaded', () => {
    // Initializations
    initTheme();
    initImagePreviews();
    initAJAXLikes();
    initAJAXFollows();
    initAJAXComments();
    initToastDismisser();
});

/**
 * CSRF Cookie Retriever helper
 */
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

/**
 * 1. Dark Mode / Light Mode toggle functionality
 */
function initTheme() {
    const themeToggleBtn = document.getElementById('theme-toggle');
    if (!themeToggleBtn) return;

    // Load saved theme or default to system preference
    const savedTheme = localStorage.getItem('theme');
    const systemPrefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    const initialTheme = savedTheme || (systemPrefersDark ? 'dark' : 'light');

    document.documentElement.setAttribute('data-theme', initialTheme);
    updateThemeUI(initialTheme, themeToggleBtn);

    themeToggleBtn.addEventListener('click', () => {
        const currentTheme = document.documentElement.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
        
        document.documentElement.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
        updateThemeUI(newTheme, themeToggleBtn);
    });
}

function updateThemeUI(theme, button) {
    const textSpan = button.querySelector('span');
    const iconContainer = button.querySelector('.theme-icon-container');
    
    if (theme === 'dark') {
        if (textSpan) textSpan.textContent = 'Light Mode';
        if (iconContainer) {
            iconContainer.innerHTML = `
                <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M12 3v2.25m6.364.386-1.591 1.591M21 12h-2.25m-.386 6.364-1.591-1.591M12 18.75V21m-4.773-4.227-1.591 1.591M5.25 12H3m4.227-4.773L5.636 5.636M15.75 12a3.75 3.75 0 1 1-7.5 0 3.75 3.75 0 0 1 7.5 0Z" />
                </svg>
            `;
        }
    } else {
        if (textSpan) textSpan.textContent = 'Dark Mode';
        if (iconContainer) {
            iconContainer.innerHTML = `
                <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M21.752 15.002A9.72 9.72 0 0 1 18 15.75c-5.385 0-9.75-4.365-9.75-9.75 0-1.33.266-2.597.748-3.752A9.753 9.753 0 0 0 3 11.25C3 16.635 7.365 21 12.75 21a9.753 9.753 0 0 0 9.002-5.998Z" />
                </svg>
            `;
        }
    }
}

/**
 * 2. File Upload Previews (for Post images & Profile avatars)
 */
function initImagePreviews() {
    // Post image preview
    const postImageInput = document.getElementById('post-image-input');
    const postPreviewContainer = document.getElementById('post-preview-container');
    const postPreviewImg = document.getElementById('post-preview-img');
    const clearPreviewBtn = document.getElementById('clear-preview-btn');

    if (postImageInput && postPreviewContainer && postPreviewImg) {
        postImageInput.addEventListener('change', function() {
            const file = this.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    postPreviewImg.src = e.target.result;
                    postPreviewContainer.style.display = 'block';
                }
                reader.readAsDataURL(file);
            } else {
                postPreviewContainer.style.display = 'none';
                postPreviewImg.src = '';
            }
        });

        if (clearPreviewBtn) {
            clearPreviewBtn.addEventListener('click', () => {
                postImageInput.value = '';
                postPreviewContainer.style.display = 'none';
                postPreviewImg.src = '';
            });
        }
    }

    // Avatar image preview
    const avatarInput = document.getElementById('avatar-upload-input');
    const avatarPreviewImg = document.getElementById('avatar-preview-img');

    if (avatarInput && avatarPreviewImg) {
        avatarInput.addEventListener('change', function() {
            const file = this.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    avatarPreviewImg.src = e.target.result;
                }
                reader.readAsDataURL(file);
            }
        });
    }
}

/**
 * 3. AJAX Likes
 */
function initAJAXLikes() {
    document.body.addEventListener('click', function(e) {
        const likeBtn = e.target.closest('.like-btn');
        if (!likeBtn) return;
        
        e.preventDefault();
        
        const postId = likeBtn.dataset.postId;
        const likeUrl = `/post/${postId}/like/`;
        const csrfToken = getCookie('csrftoken');
        const counterSpan = likeBtn.querySelector('.likes-counter');

        fetch(likeUrl, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken,
                'Content-Type': 'application/json'
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                if (data.liked) {
                    likeBtn.classList.add('liked');
                } else {
                    likeBtn.classList.remove('liked');
                }
                if (counterSpan) {
                    counterSpan.textContent = data.likes_count;
                }
            }
        })
        .catch(err => console.error('Error processing like:', err));
    });
}

/**
 * 4. AJAX Follow/Unfollow
 */
function initAJAXFollows() {
    document.body.addEventListener('click', function(e) {
        const followBtn = e.target.closest('.follow-btn');
        if (!followBtn) return;
        
        e.preventDefault();
        
        const username = followBtn.dataset.username;
        const followUrl = `/profile/${username}/follow/`;
        const csrfToken = getCookie('csrftoken');

        fetch(followUrl, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken,
                'Content-Type': 'application/json'
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Update follow button text and class
                if (data.following) {
                    followBtn.textContent = 'Unfollow';
                    followBtn.classList.remove('btn-primary');
                    followBtn.classList.add('btn-outline');
                } else {
                    followBtn.textContent = 'Follow';
                    followBtn.classList.remove('btn-outline');
                    followBtn.classList.add('btn-primary');
                }
                
                // Update follower/following counts on profile page
                const followersCountEl = document.getElementById('followers-count');
                const followingCountEl = document.getElementById('following-count');
                
                if (followersCountEl) {
                    followersCountEl.textContent = data.followers_count;
                }
                if (followingCountEl) {
                    followingCountEl.textContent = data.following_count;
                }
            } else if (data.error) {
                alert(data.error);
            }
        })
        .catch(err => console.error('Error processing follow:', err));
    });
}

/**
 * 5. AJAX Comments creation & comments deletion
 */
function initAJAXComments() {
    // Add comment
    document.body.addEventListener('submit', function(e) {
        const commentForm = e.target.closest('.comment-form');
        if (!commentForm) return;

        e.preventDefault();

        const postId = commentForm.dataset.postId;
        const url = `/post/${postId}/comment/add/`;
        const input = commentForm.querySelector('.comment-input');
        const content = input.value.trim();
        const csrfToken = getCookie('csrftoken');
        const commentsList = document.querySelector(`.comments-list[data-post-id="${postId}"]`);

        if (!content) return;

        const formData = new FormData();
        formData.append('content', content);

        fetch(url, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken
            },
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                input.value = ''; // Reset input
                
                if (commentsList) {
                    // Create comment HTML element
                    const commentEl = document.createElement('div');
                    commentEl.className = 'comment-item';
                    commentEl.dataset.commentId = data.comment_id;
                    commentEl.innerHTML = `
                        <div class="avatar-container" style="width: 32px; height: 32px;">
                            <img src="${data.avatar_url}" alt="${data.author}">
                        </div>
                        <div class="comment-content-box">
                            <span class="comment-author-name">${data.author}</span>
                            <p class="comment-text">${data.content}</p>
                            <div class="comment-meta">
                                <span>${data.created_at}</span>
                                <button class="delete-comment-btn" data-comment-id="${data.comment_id}">Delete</button>
                            </div>
                        </div>
                    `;
                    commentsList.appendChild(commentEl);
                    // Scroll to bottom
                    commentsList.scrollTop = commentsList.scrollHeight;
                }
            } else {
                alert(data.error || 'Could not add comment.');
            }
        })
        .catch(err => console.error('Error adding comment:', err));
    });

    // Delete comment
    document.body.addEventListener('click', function(e) {
        const deleteBtn = e.target.closest('.delete-comment-btn');
        if (!deleteBtn) return;

        e.preventDefault();

        if (!confirm('Are you sure you want to delete this comment?')) return;

        const commentId = deleteBtn.dataset.commentId;
        const url = `/comment/${commentId}/delete/`;
        const csrfToken = getCookie('csrftoken');
        const commentEl = deleteBtn.closest('.comment-item');

        fetch(url, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                if (commentEl) {
                    // Apply fade-out animation and then remove
                    commentEl.style.transition = 'opacity 0.25s ease, transform 0.25s ease';
                    commentEl.style.opacity = '0';
                    commentEl.style.transform = 'translateY(10px)';
                    setTimeout(() => {
                        commentEl.remove();
                    }, 250);
                }
            } else {
                alert(data.error || 'Could not delete comment.');
            }
        })
        .catch(err => console.error('Error deleting comment:', err));
    });
}

/**
 * 6. Toast notifications auto-dismiss
 */
function initToastDismisser() {
    const toasts = document.querySelectorAll('.message-toast');
    toasts.forEach(toast => {
        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            dismissToast(toast);
        }, 5000);

        // Click on X to dismiss
        const closeBtn = toast.querySelector('.toast-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                dismissToast(toast);
            });
        }
    });
}

function dismissToast(toast) {
    if (!toast.parentNode) return;
    toast.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(100%)';
    setTimeout(() => {
        toast.remove();
    }, 300);
}
