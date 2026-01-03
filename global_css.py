def render():
    return """
<style>

    /* Remove padding, but DO NOT set fixed height */
    .block-container {
        padding-top: 3rem;
        padding-left: 0;
        padding-right: 0;
        /* border: 1px solid blue; */
    }

    /* Keep header visible */
    header {
        visibility: visible !important;
        height: auto !important;
        /* border: 1px solid orange; */
    }

    /* If you want footer visible */
    /*footer {
        display: block !important;
        visibility: visible !important;
        height: auto !important;
        padding: 5px;
        text-align: center;
        border: 1px solid orange;
    } */

   .footer {
        background-color: black;
        color: white;
        padding: 10px;
        text-align: center;
        font-size: 14px;
        position: fixed; /* Optional: Fixes footer to the bottom */
        bottom: 0;
        width: 100%;
        /* border-top: 1px solid orange; */
    }

    .footer button {
    margin: 0 12px;
    }

    /* ALLOW SCROLLING – MOST IMPORTANT FIX */
    .stApp {
        width: 100vw;
        min-height: 100vh;   /* better than height */
        overflow-y: auto !important;   /* allow vertical scroll */
        overflow-x: hidden !important;
        /* border: 1px solid red; */
    }

    .iframe-wrap {
        display: flex;
        justify-content: center;
        align-items: flex-start;
        width: 100%;
        height: calc(100vh - 56px); /* minus footer */
        overflow: hidden;
    }

    .iframe-scale {
        transform-origin: top center;
        transform: scale(0.9);   /* 👈 change scale here */
    }
</style>
"""
