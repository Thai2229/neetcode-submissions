class Solution {
    /**
     * @param {number[][]} intervals
     * @return {number[][]}
     */
    merge(intervals: number[][]): number[][] {
        //keep a current interval and merge against that       

        intervals.sort((a,b) => a[0] - b[0]);
        let curr = intervals[0];
        let res = [];

        for (let i = 1; i < intervals.length;i++){
            if (intervals[i][0] <= curr[1]){
                curr[1] = Math.max(curr[1],intervals[i][1]);
            } else {
                res.push(curr);
                curr = intervals[i];
            }
        }

        res.push(curr)
        return res; 


    }
}
