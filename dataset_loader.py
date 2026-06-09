from datasets import load_dataset

def load_ag_news():

    dataset = load_dataset("ag_news")

    train_dataset = dataset["train"]
    test_dataset = dataset["test"]

    return train_dataset, test_dataset


if __name__ == "__main__":

    train_data, test_data = load_ag_news()

    print("Training Samples:", len(train_data))
    print("Testing Samples:", len(test_data))

    print("\nSample Record:")
    print(train_data[0])