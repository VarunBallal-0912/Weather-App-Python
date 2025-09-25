#include <stdio.h>
#include <stdlib.h>

// Define the structure for a node
struct Node {
    int data;
    struct Node* next;
};

// Function to add a node at the beginning
void addAtBeginning(struct Node** head, int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));

    newNode->data = value;
    newNode->next = *head;

    *head = newNode;
}

// Function to print the linked list
void printList(struct Node* head) {
    while (head != NULL) {
        printf("%d -> ", head->data);
        head = head->next;
    }
    printf("NULL\n");
}

int main() {
    struct Node* head = NULL;

    // Add elements to the linked list at the beginning
    addAtBeginning(&head, 30);
    addAtBeginning(&head, 20);
    addAtBeginning(&head, 10);

    // Print the linked list
    printf("Linked List: ");
    printList(head);

    return 0;
}